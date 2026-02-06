from __future__ import annotations

from collections import Counter

from app import create_app
from app.models import Ingredient, NutritionData

from tools.calc_calories import normalize_key


def main() -> None:
    app = create_app()

    with app.app_context():
        # Existing NutritionData keys (normalized)
        masters = set()
        for nd in NutritionData.query.all():
            k = normalize_key(getattr(nd, "name", "") or "")
            if k:
                masters.add(k)

        missing = Counter()

        for ing in Ingredient.query.all():
            k = normalize_key(getattr(ing, "name", "") or "")
            if k and k not in masters:
                missing[k] += 1

        print("Missing nutrition_data keys (normalized name):")
        for k, v in missing.most_common():
            print(f"{k}  (count={v})")


if __name__ == "__main__":
    main()
