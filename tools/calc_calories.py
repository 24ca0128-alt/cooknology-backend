from __future__ import annotations

from collections import Counter
import re
from typing import Optional, Tuple, Dict

from app import create_app
from app.extensions import db
from app.models import Recipe, NutritionData

# -----------------------------
# Settings
# -----------------------------
CUP_ML = 200.0  # Japan common cup size (200ml)

UNIT_TO_ML = {
    "tsp": 5.0,
    "teaspoon": 5.0,
    "teaspoons": 5.0,
    "tbsp": 15.0,
    "tablespoon": 15.0,
    "tablespoons": 15.0,
    "cup": CUP_ML,
    "cups": CUP_ML,
    "ml": 1.0,
    "milliliter": 1.0,
    "milliliters": 1.0,
    "l": 1000.0,
    "liter": 1000.0,
    "liters": 1000.0,
}

PIECE_UNITS = {"pc", "pcs", "piece", "pieces"}

# -----------------------------
# Normalization Helpers
# -----------------------------
NAME_MAP = {
    # Normalize variants
    "light soy sauce": "soy sauce",
    "dark soy sauce": "soy sauce",  # optional

    "corn starch": "cornstarch",
    "corn-starch": "cornstarch",

    "garlic grated": "garlic",
    "ginger grated": "ginger",
    "grated onion": "onion",

    "black pepper": "pepper",
    "salt & pepper": "salt_and_pepper",
    "salt and pepper": "salt_and_pepper",
}


def normalize_key(s: str) -> str:
    """
    Normalize ingredient/unit text to match NutritionData.name keys.
    - Lowercase
    - Split JP after slash
    - Remove parentheses content
    - Collapse spaces
    - Apply NAME_MAP
    """
    s = (s or "").strip().lower()
    if not s:
        return ""

    # Remove JP after slash: "honey / はちみつ" -> "honey"
    if "/" in s:
        s = s.split("/", 1)[0].strip()

    # Replace separators with space
    s = s.replace("-", " ")
    s = s.replace("_", " ")
    s = s.replace("&", " & ")

    # Remove parentheses
    s = re.sub(r"\(.*?\)", "", s).strip()
    s = " ".join(s.split())

    # Apply mapping after cleaning
    s = NAME_MAP.get(s, s)

    return " ".join(s.split())


def parse_float(x) -> Optional[float]:
    try:
        return float(x) if x is not None else None
    except Exception:
        return None


def _nd_score(nd: NutritionData) -> int:
    """
    Pick the 'better' NutritionData if duplicate normalized keys exist.
    Higher score means more conversion fields available.
    """
    score = 0
    for attr in ["density_g_per_ml", "grams_per_piece", "grams_per_tsp", "grams_per_tbsp", "grams_per_cup"]:
        if getattr(nd, attr, None) is not None:
            score += 1
    if getattr(nd, "kcal_per_100g", None) is not None:
        score += 1
    return score


# -----------------------------
# Unit Conversion
# -----------------------------
def to_grams_base(qty: float, unit_raw: str, nd_lookup: Dict[str, NutritionData]) -> Tuple[Optional[float], Optional[str]]:
    """
    Convert (qty, unit) into grams WITHOUT ingredient context.
    Handles:
      - g/kg/mg
      - unit-as-food (e.g., unit="onion") -> grams_per_piece(onion)
    Otherwise returns (None, reason).
    """
    unit = normalize_key(unit_raw)

    if qty is None:
        return None, "missing quantity"
    if qty <= 0:
        return None, "non-positive quantity"

    # Direct grams
    if unit in {"g", "gram", "grams"}:
        return qty, None
    if unit in {"kg", "kilogram", "kilograms"}:
        return qty * 1000.0, None
    if unit == "mg":
        return qty / 1000.0, None

    # to taste / empty
    if unit in {"", "to taste", "taste"}:
        return None, "to taste / empty unit"

    # unit is a FOOD NAME like "onion", "egg"
    if unit in nd_lookup:
        nd_unit = nd_lookup[unit]
        if nd_unit.grams_per_piece is not None:
            return qty * float(nd_unit.grams_per_piece), None
        return None, f"unit-as-food '{unit}' missing grams_per_piece"

    # Needs ingredient context
    if unit in PIECE_UNITS:
        return None, "piece unit needs ingredient context"
    if unit in UNIT_TO_ML:
        return None, "volume unit needs ingredient context"

    return None, f"unsupported unit '{unit}'"


def to_grams_with_ingredient(
    qty: float,
    unit_raw: str,
    nd_ing: NutritionData,
    nd_lookup: Dict[str, NutritionData],
) -> Tuple[Optional[float], Optional[str]]:
    """
    Convert using ingredient's NutritionData (nd_ing) for:
      - piece units
      - volume units via grams_per_* or density
    """
    unit = normalize_key(unit_raw)

    grams, reason = to_grams_base(qty, unit, nd_lookup)
    if grams is not None:
        return grams, None

    # piece units
    if reason == "piece unit needs ingredient context":
        if nd_ing.grams_per_piece is None:
            return None, "missing grams_per_piece"
        return qty * float(nd_ing.grams_per_piece), None

    # volume units
    if reason == "volume unit needs ingredient context":
        # tsp
        if unit in {"tsp", "teaspoon", "teaspoons"}:
            if nd_ing.grams_per_tsp is not None:
                return qty * float(nd_ing.grams_per_tsp), None
            if nd_ing.density_g_per_ml is not None:
                return (qty * UNIT_TO_ML["tsp"]) * float(nd_ing.density_g_per_ml), None
            return None, "missing grams_per_tsp and density_g_per_ml"

        # tbsp
        if unit in {"tbsp", "tablespoon", "tablespoons"}:
            if nd_ing.grams_per_tbsp is not None:
                return qty * float(nd_ing.grams_per_tbsp), None
            if nd_ing.density_g_per_ml is not None:
                return (qty * UNIT_TO_ML["tbsp"]) * float(nd_ing.density_g_per_ml), None
            return None, "missing grams_per_tbsp and density_g_per_ml"

        # cup
        if unit in {"cup", "cups"}:
            if nd_ing.grams_per_cup is not None:
                return qty * float(nd_ing.grams_per_cup), None
            if nd_ing.density_g_per_ml is not None:
                return (qty * UNIT_TO_ML["cup"]) * float(nd_ing.density_g_per_ml), None
            return None, "missing grams_per_cup and density_g_per_ml"

        # ml / l
        if unit in {"ml", "milliliter", "milliliters", "l", "liter", "liters"}:
            if nd_ing.density_g_per_ml is None:
                return None, "missing density_g_per_ml"
            ml = qty * float(UNIT_TO_ML.get(unit, 1.0))
            return ml * float(nd_ing.density_g_per_ml), None

        return None, f"unsupported volume unit '{unit}'"

    return None, reason


def main():
    app = create_app()

    with app.app_context():
        # Build normalized lookup for NutritionData
        nd_lookup: Dict[str, NutritionData] = {}
        for nd in NutritionData.query.all():
            key = normalize_key(getattr(nd, "name", "") or "")
            if not key:
                continue
            if key not in nd_lookup:
                nd_lookup[key] = nd
            else:
                if _nd_score(nd) > _nd_score(nd_lookup[key]):
                    nd_lookup[key] = nd

        updated_recipes = 0
        updated_ingredients = 0

        skip_reasons = Counter()
        missing_keys = Counter()

        recipes = Recipe.query.all()

        for r in recipes:
            total_kcal = 0.0
            has_any = False

            for ing in (r.ingredients or []):
                ing_name = normalize_key(getattr(ing, "name", "") or "")
                qty = parse_float(getattr(ing, "quantity", None))
                unit = getattr(ing, "unit", None) or ""

                if not ing_name:
                    ing.calories = None
                    skip_reasons["empty ingredient name"] += 1
                    continue

                nd_ing = nd_lookup.get(ing_name)
                if not nd_ing:
                    ing.calories = None
                    missing_keys[ing_name] += 1
                    skip_reasons["missing NutritionData"] += 1
                    continue

                if qty is None or qty <= 0:
                    ing.calories = None
                    skip_reasons["missing or non-positive quantity"] += 1
                    continue

                grams, reason = to_grams_with_ingredient(qty, unit, nd_ing, nd_lookup)
                if grams is None:
                    ing.calories = None
                    skip_reasons[reason or "unknown conversion reason"] += 1
                    continue

                kcal_per_100g = float(getattr(nd_ing, "kcal_per_100g", 0.0) or 0.0)
                kcal = (float(grams) / 100.0) * kcal_per_100g

                ing.calories = int(round(kcal))
                total_kcal += kcal
                has_any = True
                updated_ingredients += 1

            # Important: If nothing could be calculated, set to None instead of leaving old 0
            if has_any:
                r.total_calories = int(round(total_kcal))
                updated_recipes += 1
            else:
                r.total_calories = None

        db.session.commit()

        print("✅ calc_calories.py DONE")
        print(f"Updated recipes: {updated_recipes}")
        print(f"Updated ingredients: {updated_ingredients}")

        print("\nTop skip reasons:")
        for k, v in skip_reasons.most_common(15):
            print(f"- {k}: {v}")

        print("\nTop missing NutritionData keys:")
        for k, v in missing_keys.most_common(20):
            print(f"- {k}: {v}")


if __name__ == "__main__":
    main()
