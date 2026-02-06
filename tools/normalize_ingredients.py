from __future__ import annotations
import argparse
from app import create_app
from app.extensions import db
from app.models import Ingredient
from tools.calc_calories import normalize_key


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Show changes without updating DB")
    args = parser.parse_args()

    app = create_app()

    with app.app_context():
        ingredients = Ingredient.query.all()
        updated = 0

        for ing in ingredients:
            old = (getattr(ing, "name", "") or "").strip()
            new = normalize_key(old)

            # Skip empty / garbage
            if not old or not new:
                continue

            if old != new:
                print(f"{old}  ->  {new}")
                if not args.dry_run:
                    ing.name = new
                updated += 1

        if args.dry_run:
            print("================================")
            print(f"DRY RUN done. Would update: {updated}")
            return

        db.session.commit()
        print("================================")
        print(f"Normalization done. Updated: {updated}")


if __name__ == "__main__":
    main()
