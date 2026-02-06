from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Tuple, List, Dict
from app.models import NutritionData


@dataclass
class CalorieLine:
    name: str
    quantity: Optional[float]
    unit: Optional[str]
    grams: Optional[float]
    kcal: Optional[float]
    missing_reason: Optional[str] = None


def _normalize_key(name: str) -> str:
    return (name or "").strip().lower()


def _parse_float(x) -> Optional[float]:
    try:
        return float(x) if x is not None else None
    except Exception:
        return None


def _to_grams(qty: float, unit: str, data: NutritionData) -> Tuple[Optional[float], Optional[str]]:
    u = (unit or "").strip().lower()

    if u in {"g", "gram", "grams"}:
        return qty, None

    if u in {"kg", "kilogram", "kilograms"}:
        return qty * 1000.0, None

    if u in {"ml", "milliliter", "milliliters", "l", "liter", "liters"}:
        if data.density_g_per_ml is None:
            return None, "missing density_g_per_ml"
        factor = 1000.0 if "l" in u and "ml" not in u else 1.0
        return qty * factor * float(data.density_g_per_ml), None

    if u in {"tsp", "teaspoon", "teaspoons"}:
        if data.grams_per_tsp is None:
            return None, "missing grams_per_tsp"
        return qty * float(data.grams_per_tsp), None

    if u in {"tbsp", "tablespoon", "tablespoons"}:
        if data.grams_per_tbsp is None:
            return None, "missing grams_per_tbsp"
        return qty * float(data.grams_per_tbsp), None

    if u in {"cup", "cups"}:
        if data.grams_per_cup is None:
            return None, "missing grams_per_cup"
        return qty * float(data.grams_per_cup), None

    if u in {"piece", "pieces", "pc", "pcs"}:
        if data.grams_per_piece is None:
            return None, "missing grams_per_piece"
        return qty * float(data.grams_per_piece), None

    return None, f"unsupported unit '{u}'"


def calculate_recipe_calories(recipe) -> Dict:
    """
    Returns:
      {
        "total_kcal": int,
        "missing": [ {name, reason}... ],
        "lines": [ {name, qty, unit, grams, kcal}... ]
      }
    """
    lines: List[CalorieLine] = []
    missing: List[Dict] = []
    total = 0.0

    for ing in (recipe.ingredients or []):
        key = _normalize_key(getattr(ing, "name", ""))
        qty = _parse_float(getattr(ing, "quantity", None))
        unit = (getattr(ing, "unit", None) or "").strip()

        nd = NutritionData.query.filter_by(name=key).first()
        if nd is None:
            lines.append(CalorieLine(name=key, quantity=qty, unit=unit, grams=None, kcal=None, missing_reason="Not found in NutritionData"))
            missing.append({"name": key, "reason": "Not found in database"})
            continue

        if qty is None or qty <= 0:
            lines.append(CalorieLine(name=key, quantity=qty, unit=unit, grams=None, kcal=None, missing_reason="missing quantity"))
            missing.append({"name": key, "reason": "missing quantity"})
            continue

        grams, reason = _to_grams(qty, unit, nd)
        if grams is None:
            lines.append(CalorieLine(name=key, quantity=qty, unit=unit, grams=None, kcal=None, missing_reason=reason))
            missing.append({"name": key, "reason": reason})
            continue

        kcal = float(grams) * (float(nd.kcal_per_100g) / 100.0)
        total += kcal

        lines.append(CalorieLine(name=key, quantity=qty, unit=unit, grams=float(grams), kcal=float(kcal)))

    return {
        "total_kcal": int(round(total, 1)),
        "missing": missing,
        "lines": [
            {
                "name": x.name,
                "quantity": x.quantity,
                "unit": x.unit,
                "grams": round(x.grams, 1) if x.grams else None,
                "kcal": round(x.kcal, 1) if x.kcal else None,
                "missing_reason": x.missing_reason
            }
            for x in lines
        ],
    }
