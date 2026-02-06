from __future__ import annotations

from app import create_app
from app.extensions import db
from app.models import NutritionData
from sqlalchemy import func

# Optional: reuse normalizer if you have it (recommended)
try:
    from tools.calc_calories import normalize_key as _normalize_key
except Exception:
    _normalize_key = None


def norm_key(s: str) -> str:
    """Normalize keys to match NutritionData.name consistently."""
    s = (s or "").strip()
    if not s:
        return ""
    if _normalize_key:
        return _normalize_key(s)
    return s.lower()


def add_if_not_exists(
    key: str,
    kcal: float,
    density: float | None = None,
    g_piece: float | None = None,
    g_tsp: float | None = None,
    g_tbsp: float | None = None,
    g_cup: float | None = None,
) -> None:
    """Insert NutritionData if not exists (case-insensitive check)."""
    clean_key = norm_key(key)
    if not clean_key:
        return

    # Case-insensitive existence check (safe even if DB already has mixed-case rows)
    exists = (
        NutritionData.query
        .filter(func.lower(NutritionData.name) == clean_key.lower())
        .first()
    )
    if exists:
        print(f"Skip (exists): {clean_key}")
        return

    nd = NutritionData(
        name=clean_key,
        kcal_per_100g=kcal,
        density_g_per_ml=density,
        grams_per_piece=g_piece,
        grams_per_tsp=g_tsp,
        grams_per_tbsp=g_tbsp,
        grams_per_cup=g_cup,
    )
    db.session.add(nd)
    print(f"Inserted: {clean_key}")


def seed_nutrition_master() -> None:
    app = create_app()
    with app.app_context():
        # Ensure tables exist
        db.create_all()

        print("Starting NutritionData seeding (expanded dataset)...")

        # =========================
        # Protein
        # =========================
        add_if_not_exists("chicken breast", 105)

        # =========================
        # Sauces & Oils
        # =========================
        add_if_not_exists("soy sauce", 53, density=1.20)
        add_if_not_exists("light soy sauce (sauce)", 53, density=1.20)
        add_if_not_exists("light soy sauce (marinade)", 53, density=1.20)

        add_if_not_exists("sesame oil", 884, density=0.92)
        add_if_not_exists("sugar", 387)
        add_if_not_exists("light brown sugar", 380)
        add_if_not_exists("ketchup", 112)
        add_if_not_exists("worcestershire sauce", 78)

        # =========================
        # Starch / Flour
        # =========================
        add_if_not_exists("cornstarch", 381)
        add_if_not_exists("katakuriko (mix-in)", 330)
        add_if_not_exists("katakuriko (coating)", 330)
        add_if_not_exists("flour (coating)", 364)

        # =========================
        # Curry Roux
        # =========================
        add_if_not_exists("Japanese curry roux (Golden Curry)", 507)

        # =========================
        # Vegetables (avg raw)
        # =========================
        add_if_not_exists("onion", 40, g_piece=150)
        add_if_not_exists("carrot", 41, g_piece=60)
        add_if_not_exists("potato", 77, g_piece=150)
        add_if_not_exists("sweet potato", 86, g_piece=130)
        add_if_not_exists("red bell pepper", 31, g_piece=120)
        add_if_not_exists("spring onion greens", 32, g_piece=15)
        # =========================
        # Pizza add-ons (for your new recipe)
        # =========================
        add_if_not_exists("chicken thigh", 177)          # kcal/100g (approx raw)
        add_if_not_exists("oil", 884, density=0.92)      # generic oil, same as common vegetable oil
        add_if_not_exists("sake", 103, density=1.00)     # kcal/100g approx; density ~1
        add_if_not_exists("rice cake", 235)              # kcal/100g (mochi/rice cake)
        add_if_not_exists("cheese", 400)                 # kcal/100g (generic)
        add_if_not_exists("mayonnaise", 680)             # kcal/100g (generic)
        add_if_not_exists("nori", 300)                   # kcal/100g (generic dried seaweed)
        # =========================
        # Yakitori
        # =========================
        add_if_not_exists("yakitori sauce", 120, density=1.10)
        # =========================
        # Oyakodon essentials
        # =========================
        add_if_not_exists("white rice", 130)      # cooked rice kcal/100g
        add_if_not_exists("egg", 155)             # whole egg kcal/100g
        add_if_not_exists("olive oil", 884, density=0.92)
        # =========================
        # Miso soup essentials
        # =========================
        add_if_not_exists("turnip", 28, g_piece=150)
        add_if_not_exists("firm tofu", 76)
        add_if_not_exists("miso", 199)
        add_if_not_exists("white wine", 82, density=1.0)

        # =========================
        # Missing keys fixes (from list_missing_nutrition.py)
        # =========================

        # Basic vegetables / aromatics
        add_if_not_exists("tomato", 18, g_piece=120)
        add_if_not_exists("garlic", 149, g_piece=3)          # 1 clove ~3g
        add_if_not_exists("ginger", 80, g_piece=5)           # small piece ~5g
        add_if_not_exists("cucumber", 15, g_piece=200)
        add_if_not_exists("lettuce", 15, g_piece=50)

        # Liquids / 0 kcal
        add_if_not_exists("water", 0, density=1.00)

        # Vinegar / juice
        add_if_not_exists("apple cider vinegar", 22, density=1.00)
        add_if_not_exists("beet juice", 43, density=1.00)

        # Spices / seasonings
        add_if_not_exists("baking soda", 0)
        add_if_not_exists("cayenne pepper", 318)
        add_if_not_exists("cinnamon", 247)
        add_if_not_exists("pepper", 251)
        add_if_not_exists("salt", 0)

        # Powder / flour / seeds
        add_if_not_exists("flour", 364)
        add_if_not_exists("garlic powder", 331)
        add_if_not_exists("sesame seeds", 573)

        # Sauces (missing)
        add_if_not_exists("oyster sauce", 50, density=1.20)
        add_if_not_exists("hoisin sauce", 220, density=1.30)
        add_if_not_exists("honey", 304, density=1.42)

        # Carbs
        add_if_not_exists("rice", 130)                 # cooked rice kcal/100g (same as white rice)
        add_if_not_exists("cooked rice (serving)", 130)
        add_if_not_exists("pasta", 371)                # dry pasta approx

        # Curry roux alias (you already have Golden Curry key)
        add_if_not_exists("japanese curry roux", 507)

        # Brown sugar alias (you already have light brown sugar)
        add_if_not_exists("brown sugar", 380)

        # Katakuriko alias (you already have mix-in / coating)
        add_if_not_exists("katakuriko", 330)

        # Optional: keep these if they appear exactly like this in ingredient_key
        add_if_not_exists("soy sauce / しょうゆ", 53, density=1.20)
        add_if_not_exists("mirin / みりん", 241, density=1.00)
        add_if_not_exists("salt / 塩", 0)
        add_if_not_exists("ground ginger / しょうが粉", 80)

        # =========================
        # Noodle Soup missing keys
        # =========================
        add_if_not_exists("noodles", 150)           # boiled noodles (approx kcal/100g)
        add_if_not_exists("green vegetables", 20)  # leafy greens avg kcal/100g
        add_if_not_exists("beef base", 250)        # concentrate (rough)
        add_if_not_exists("scallions", 32, g_piece=15)
        add_if_not_exists("chili oil", 884, density=0.92)
        add_if_not_exists("chicken stock", 10)

        # =========================
        # Chicken Hearts Stir-fry missing keys
        # =========================
        add_if_not_exists("chicken hearts", 185)                 # kcal/100g approx
        add_if_not_exists("preserved vegetables", 40)            # pickled veg approx
        add_if_not_exists("garlic chili paste", 120, density=1.10)
        add_if_not_exists("shaoxing wine", 90, density=1.00)
        add_if_not_exists("black vinegar", 20, density=1.00)
        add_if_not_exists("jalapeno", 29, g_piece=45)
        add_if_not_exists("white pepper", 296)

        # =========================
        # Missing nutrition keys (add)
        # =========================
        add_if_not_exists("chinese cabbage", 16, g_piece=800)   # approx per head
        add_if_not_exists("bell pepper", 31, g_piece=120)

        add_if_not_exists("cashew nuts", 553)          # kcal/100g
        add_if_not_exists("fish sauce", 35, density=1.20)

        add_if_not_exists("five spice", 300)
        add_if_not_exists("chicken spice", 250)

        add_if_not_exists("ketjap manis", 260, density=1.25)

        add_if_not_exists("lemon", 29, g_piece=120)
        add_if_not_exists("lemon zest", 47)

        add_if_not_exists("milk", 61, density=1.03)

        add_if_not_exists("cumin", 375)
        add_if_not_exists("salt_and_pepper", 0)

        # These should already be handled by normalize "/" → English,
        # but add anyway if you keep bilingual strings in DB
        add_if_not_exists("beet juice", 43, density=1.00)
        add_if_not_exists("brown sugar", 380)
        add_if_not_exists("cayenne pepper", 318)
        add_if_not_exists("cinnamon", 247)
        add_if_not_exists("garlic powder", 331)
        add_if_not_exists("hoisin sauce", 220, density=1.30)
        add_if_not_exists("honey", 304, density=1.42)
        add_if_not_exists("oyster sauce", 50, density=1.20)

        add_if_not_exists("oyster sauce", 51, density=1.15)
        add_if_not_exists("dark soy sauce", 53, density=1.20)
        add_if_not_exists("thai basil", 23)
        add_if_not_exists("thai chili", 40)
        add_if_not_exists("shallot", 72, g_piece=40)
        add_if_not_exists("ground chicken", 170)

        # =========================
        # Spices / basics (for W-1)
        # =========================
        add_if_not_exists("black pepper", 251, g_tsp=2.3)
        add_if_not_exists("garlic powder", 331, g_tsp=3.1)
        add_if_not_exists("onion powder", 341, g_tsp=2.4)
        add_if_not_exists("dried thyme", 276, g_tsp=0.8)
        add_if_not_exists("paprika", 282, g_tsp=2.3)
        add_if_not_exists("chicken broth", 15, density=1.0)

        add_if_not_exists("chicken wings", 203)
        add_if_not_exists("bbq sauce", 150, density=1.10)
        add_if_not_exists("baking powder", 53, g_tsp=4.0)

        # =========================
        # Western (for W-3 / sauces / herbs)
        # =========================
        add_if_not_exists("mushrooms", 22)          # kcal/100g
        add_if_not_exists("tomato paste", 82)       # kcal/100g
        add_if_not_exists("parsley", 36)            # kcal/100g
        add_if_not_exists("onion", 40, g_piece=150) # already may exist but safe
        add_if_not_exists("garlic", 149)            # if missing in your list
        add_if_not_exists("chicken broth", 15, density=1.0)  # if missing
        add_if_not_exists("white wine", 82, density=1.0)      # already may exist

        # =========================
        # Western (for W-2)
        # =========================
        add_if_not_exists("chicken wings", 203)      # kcal/100g approx
        add_if_not_exists("bbq sauce", 150, density=1.10)
        add_if_not_exists("baking powder", 53)       # small, kcal effect tiny

        add_if_not_exists("green bell pepper", 20, g_piece=120)
        add_if_not_exists("tomatoes", 18)
        add_if_not_exists("parsley", 36)

        # =========================
        # W-6 Italian (basic keys)
        # =========================
        add_if_not_exists("celery", 16, g_piece=40)          # 1 stalk ~ 40g
        add_if_not_exists("garlic", 149)
        add_if_not_exists("crushed tomatoes", 18)
        add_if_not_exists("red wine", 82, density=1.0)
        add_if_not_exists("rosemary", 131)
        add_if_not_exists("sage", 315)
        add_if_not_exists("black olives", 115)
        add_if_not_exists("capers", 23)
        add_if_not_exists("parsley", 36)

        add_if_not_exists("tortilla", 310)
        add_if_not_exists("caesar dressing", 450)
        add_if_not_exists("parmesan cheese", 431)

        add_if_not_exists("coconut milk", 230)   # per 100g approx (adjust later)
        add_if_not_exists("mango", 60)
        add_if_not_exists("mango puree", 60)
        add_if_not_exists("curry powder", 325)

        add_if_not_exists("beef", 250)
        add_if_not_exists("white rice", 180)
        add_if_not_exists("green pepper", 22, g_piece=35)
        add_if_not_exists("bamboo shoots", 27)
        add_if_not_exists("oyster sauce", 78, density=1.20)
        add_if_not_exists("katakuriko", 330, g_tsp=3.0)
        add_if_not_exists("soy sauce", 53, density=1.20, g_tbsp=18)

        # =========================
        # Spices / Seasonings (missing)
        # =========================
        add_if_not_exists("black pepper", 251, g_tsp=2.3)
        add_if_not_exists("cumin", 375, g_tsp=2.1)
        add_if_not_exists("cayenne pepper", 318, g_tsp=1.8)
        add_if_not_exists("cinnamon", 247, g_tsp=2.6)
        add_if_not_exists("five spice", 300, g_tsp=2.0)  # approx

        # =========================
        # Aromatics
        # =========================
        add_if_not_exists("garlic", 149)
        add_if_not_exists("ginger", 80)
        add_if_not_exists("garlic (grated)", 149)
        add_if_not_exists("ginger (grated)", 80)
        add_if_not_exists("garlic powder", 331, g_tsp=3.1)

        # =========================
        # Sauces
        # =========================
        add_if_not_exists("hoisin sauce", 220, density=1.15)
        add_if_not_exists("oyster sauce", 78, density=1.20)
        add_if_not_exists("fish sauce", 35, density=1.20)

        # If your ingredients are stored like "xxx / 日本語", add those exact keys too:
        add_if_not_exists("hoisin sauce / 海鮮醤", 220, density=1.15)
        add_if_not_exists("oyster sauce / オイスターソース", 78, density=1.20)

        # =========================
        # Vegetables / Nuts
        # =========================
        add_if_not_exists("bell pepper", 31, g_piece=120)
        add_if_not_exists("lemon", 29, g_piece=100)
        add_if_not_exists("lemon zest", 0)  # negligible
        add_if_not_exists("cashew nuts", 553)
        add_if_not_exists("chinese cabbage", 12, g_piece=400)

        # =========================
        # Chinese stir-fry helpers
        # =========================
        add_if_not_exists("broccoli (boiled) / ボイルブロッコリー", 35)
        add_if_not_exists("gochujang / コチュジャン", 200, density=1.15)   # approx
        add_if_not_exists("tenmenjiang / 甜麺醤", 250, density=1.20)        # approx
        add_if_not_exists("beef (komagire) / 牛こま肉", 250)

        add_if_not_exists("akame-imo (taro/yam)", 140)  # approx kcal/100g

        # =========================
        # Salad / Seaweed / Beef shabu (missing keys)
        # =========================
        add_if_not_exists("wakame", 140)                 # dried wakame kcal/100g (approx)
        add_if_not_exists("sesame seeds", 573)           # kcal/100g
        add_if_not_exists("vinegar", 18, density=1.0)    # kcal/100g (very low), density ~1

        # Beef naming variants (choose one or add both)
        add_if_not_exists("beef", 250)                   # kcal/100g (raw approx)
        add_if_not_exists("beef (thin sliced)", 250)     # alias to avoid missing

        # If your recipe uses this exact string sometimes:
        add_if_not_exists("beef (thin sliced) / 牛肉薄切り", 250)

        add_if_not_exists("beef steak", 250)

        # aliases for JP/EN mixed names (so calc script can match)
        add_if_not_exists("Soy sauce / しょうゆ", 53, density=1.20)
        add_if_not_exists("Sake / 酒", 103, density=1.00)
        add_if_not_exists("Sesame oil / ごま油", 884, density=0.92)
        add_if_not_exists("Onion / たまねぎ", 40, g_piece=150)
        add_if_not_exists("Beef slices / 牛切り落とし肉", 250)
        # ...etc (add aliases as needed)

        add_if_not_exists("sesame seeds", 573)
        add_if_not_exists("green onion", 32, g_piece=15)

        add_if_not_exists("zucchini", 17, g_piece=200)
        add_if_not_exists("eggplant", 25, g_piece=300)
        add_if_not_exists("gochujang", 200, density=1.15)
        add_if_not_exists("sesame seeds", 573)

        add_if_not_exists("kaga thick cucumber", 15, g_piece=300)  # cucumber ~15 kcal/100g

        add_if_not_exists("sweet potato noodles (dangmyeon)", 350)  # dry approx kcal/100g
        add_if_not_exists("spinach", 23)
        add_if_not_exists("mushroom", 22)

        add_if_not_exists("zenmai (fernbrake)", 28)      # approx kcal/100g
        add_if_not_exists("mung bean sprouts", 30)       # approx kcal/100g

        add_if_not_exists("vinegar", 18, density=1.0)
        add_if_not_exists("green onion", 32, g_piece=15)
        add_if_not_exists("flour", 364)

        add_if_not_exists("green onion", 32, g_piece=15)
        add_if_not_exists("water", 0, density=1.0)

        add_if_not_exists("ground beef", 250)
        add_if_not_exists("cabbage", 23, g_piece=600)
        add_if_not_exists("dumpling wrappers", 280)   # approx kcal/100g (varies by brand)

        add_if_not_exists("beef", 250)              # kcal/100g (approx)
        add_if_not_exists("komatsuna", 14)          # kcal/100g (approx)
        add_if_not_exists("thai chili", 40)         # kcal/100g (approx)
        add_if_not_exists("light soy sauce", 53, density=1.20)
        add_if_not_exists("water", 0, density=1.0)

        add_if_not_exists("beef", 250)  # kcal/100g (approx)
        add_if_not_exists("shiso leaves", 37)  # kcal/100g (approx)
        add_if_not_exists("lime juice", 25, density=1.0)

        # =========================
        # Beef curry - missing keys
        # =========================
        add_if_not_exists("beef", 250)              # kcal/100g (approx raw)
        add_if_not_exists("tomato", 18, g_piece=120)
        add_if_not_exists("garlic", 149)            # kcal/100g
        add_if_not_exists("ginger", 80)             # kcal/100g
        add_if_not_exists("green chili", 40, g_piece=10)

        add_if_not_exists("turmeric", 312)
        add_if_not_exists("paprika", 282)
        add_if_not_exists("ground coriander", 298)

        # =========================
        # Beef Fry - add missing keys (approx)
        # =========================
        add_if_not_exists("beef", 250)
        add_if_not_exists("garlic", 149)
        add_if_not_exists("ginger", 80)
        add_if_not_exists("green chili", 40, g_piece=10)
        add_if_not_exists("tomato", 18, g_piece=120)   # optional (not for beef fry)

        add_if_not_exists("fish sauce", 35, density=1.2)
        add_if_not_exists("lime juice", 25, density=1.03)

        # NOTE: pepper/salt calories are ~0 (can still add if you want)
        add_if_not_exists("pepper", 251)   # per 100g, but tsp amount is tiny
        add_if_not_exists("salt", 0)

        add_if_not_exists("salted mackerel", 250)   # kcal/100g (approx)
        add_if_not_exists("vinegar", 18, density=1.01)  # optional

        # fish
        add_if_not_exists("salted mackerel", 250)   # kcal/100g (estimate)

        # sauces / basics
        add_if_not_exists("vinegar", 18, density=1.00)  # kcal/100g low
        add_if_not_exists("water", 0, density=1.00)

        # spice
        add_if_not_exists("red chili", 40, g_piece=10)   # small chili ~10g

        # =========================
        # Saba miso-ni essentials (approx)
        # =========================
        add_if_not_exists("mackerel", 250)               # kcal/100g (approx)
        add_if_not_exists("miso", 199)                  # kcal/100g
        add_if_not_exists("mirin", 241, density=1.20)   # sweet cooking wine
        add_if_not_exists("sake", 103, density=1.00)
        add_if_not_exists("scallions", 32, g_piece=15)  # or use "spring onion greens" if that's your key
        add_if_not_exists("ginger", 80)

        #Salmon
        # =========================
        # Fish / Veg / Seasonings for salmon simmer
        # =========================
        add_if_not_exists("salmon", 208)                 # kcal/100g (approx raw salmon)
        add_if_not_exists("daikon", 18, g_piece=300)     # kcal/100g
        add_if_not_exists("burdock", 65)                # kcal/100g (gobo)
        add_if_not_exists("maitake", 22)                # kcal/100g (optional)
        add_if_not_exists("dashi soy sauce", 53, density=1.20, g_tbsp=18)  # treat similar to soy sauce

        # liquids/spoon conversions (so sake/mirin won't be wrong)
        add_if_not_exists("sake", 103, density=1.00, g_tbsp=15, g_tsp=5)
        add_if_not_exists("mirin", 241, density=1.00, g_tbsp=15, g_tsp=5)
        add_if_not_exists("soy sauce", 53, density=1.20, g_tbsp=18, g_tsp=6)
        add_if_not_exists("oil", 884, density=0.92, g_tbsp=13.5, g_tsp=4.5)
        add_if_not_exists("sugar", 387, g_tsp=4, g_tbsp=12)

        add_if_not_exists("shimeji", 22)
        add_if_not_exists("eringi", 24)
        add_if_not_exists("butter", 717)

        #Hokke
        # =========================
        # Hokke Tsumire Soup extras
        # =========================
        add_if_not_exists("hokke mince", 170)          # kcal/100g (fish mince rough avg)
        add_if_not_exists("dashi stock", 5, density=1.0)  # near-zero, but not 0
        add_if_not_exists("enoki mushroom", 37)
        add_if_not_exists("leek", 28)
        add_if_not_exists("green onion", 32)
        add_if_not_exists("ginger (grated)", 80)
        add_if_not_exists("hokke", 170, g_piece=160)  # 1 piece ≒ 80g (estimate)
        add_if_not_exists("cabbage", 23)  

        #Pork
        add_if_not_exists("pork belly", 518)
        add_if_not_exists("daikon", 18, g_piece=300)   # approx
        add_if_not_exists("ginger (grated)", 80)
        # =========================
        # Pork + Nira
        # =========================
        #add_if_not_exists("pork", 260)            # kcal/100g (approx, depends cut)
        add_if_not_exists("garlic chives", 30)   # kcal/100g

        # =========================
        # Miso Soup essentials
        # =========================
        add_if_not_exists("wakame", 138)        # dried wakame ~ 1 tsp = 1g (approx)
        add_if_not_exists("dashi powder", 200)  # dashi powder 1 tsp ~ 2g (approx)

        # miso already exists in your file, but needs grams_per_tbsp for tbsp conversion
        # If "miso" already exists, you must UPDATE it in DB or delete row then re-seed.
        add_if_not_exists("miso", 199, g_tbsp=18.0)        # miso 1 tbsp ~ 18g (approx)

        # =========================
        # Vegetables (avg raw)
        # =========================
        add_if_not_exists("broccoli", 34)
        add_if_not_exists("cabbage", 23)
        add_if_not_exists("chinese cabbage", 14)   # napa cabbage (hakusai)
        add_if_not_exists("mayonnaise (tbsp)", 680, g_tbsp=15)
        add_if_not_exists("sesame seeds (tsp)", 573, g_tsp=3)


        db.session.commit()
        print("NutritionData seeding DONE ✅")


if __name__ == "__main__":
    seed_nutrition_master()
