from app import create_app
from app.extensions import db
from app.models import User, Recipe, Ingredient

app = create_app()
with app.app_context():
    # ---------------------------
    # 1) Ensure demo user exists
    # ---------------------------
    email = "demo@example.com"
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User(username="demo_user", email=email)
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()
        print("Created demo user")

    # ---------------------------
    # Helper: create simple recipe
    # ---------------------------
    def create_recipe_if_not_exists(title, ingredient_names):
        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Demo recipe",
            instructions="Demo instructions",
            servings=1,
        )
        db.session.add(recipe)
        db.session.commit()

        for name in ingredient_names:
            ing = Ingredient(
                recipe_id=recipe.id,
                name=name,
            )
            db.session.add(ing)

        db.session.commit()
        print(f"Created recipe '{title}'")

    # ---------------------------
    # 2) Karaage (1 serving) from your Word file
    #    Assumption: 1kg recipe -> 1 serving = 250g chicken (scale 0.25)
    # ---------------------------
    def create_karaage_if_not_exists():
        title = "Chicken Breast Karaage (1 serving)"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return

        instructions = (
            "EN:\n"
            "1) Cut chicken breast into bite-sized pieces.\n"
            "2) Mix chicken with grated onion, soy sauce, sake, sugar, sesame oil, ginger, garlic, salt & pepper.\n"
            "3) Add katakuriko (potato starch) into the marinade, mix well, and rest for 2 hours.\n"
            "4) Just before frying, coat with flour + katakuriko (1:1). Deep-fry until golden.\n\n"
            "JP:\n"
            "1) 鶏むね肉を一口大に切る。\n"
            "2) すりおろし玉ねぎ、醤油、酒、砂糖、ごま油、生姜、にんにく、塩こしょうで下味をつける。\n"
            "3) 片栗粉を加えて混ぜ、2時間ほど休ませる。\n"
            "4) 揚げる直前に薄力粉＋片栗粉（1:1）をまぶして揚げる。\n"
        )

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Deep-fried chicken (Karaage) scaled to 1 serving.",
            instructions=instructions,
            servings=1,
            cook_time_minutes=150,   # includes 2h rest roughly (adjust if you want)
            total_calories=None,
            is_child_friendly=False,
            cuisine_type="Japanese",
        )
        db.session.add(recipe)
        db.session.commit()

        # Ingredient list (quantity/unit). Calories are left None for now.
        ingredients = [
            {"name": "chicken breast", "quantity": 250, "unit": "g"},
            {"name": "grated onion", "quantity": 0.125, "unit": "onion"},   # 1/8 onion
            {"name": "soy sauce", "quantity": 2.25, "unit": "tsp"},         # 0.75 tbsp = 2.25 tsp
            {"name": "sake", "quantity": 2.25, "unit": "tsp"},
            {"name": "sugar", "quantity": 0.25, "unit": "tsp"},
            {"name": "sesame oil", "quantity": 0.25, "unit": "tsp"},
            {"name": "ginger (grated)", "quantity": None, "unit": None},   # to taste
            {"name": "garlic (grated)", "quantity": None, "unit": None},   # to taste
            {"name": "salt & pepper", "quantity": None, "unit": None},     # to taste
            {"name": "katakuriko (mix-in)", "quantity": 0.75, "unit": "tsp"},  # 0.25 tbsp = 0.75 tsp
            {"name": "flour (coating)", "quantity": 1.0, "unit": "tbsp"},
            {"name": "katakuriko (coating)", "quantity": 1.0, "unit": "tbsp"},
        ]

        for item in ingredients:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=item["name"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                    calories=None,
                )
            )

        db.session.commit()
        print(f"Created recipe '{title}' with ingredients")
    
    #----------------------------
    #Chicken Teriyaki(1 serving)
    #----------------------------
    def create_teriyaki_if_not_exists():
        title = "Chicken Teriyaki(1 serving)"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return
        instructions = (
            "EN:\n"
            "1) Cut the chicken into bite-sized pieces and marinate.\n"
            "2) Mix teriyaki sauce ingredients.\n"
            "3) Heat oil, cook chicken, season with salt & pepper.\n"
            "4) Add sauce and cook until glazed.\n"
            "5) Finish with sesame seeds and spring onion.\n\n"
            "JP:\n"
            "1) 鶏むね肉を一口大に切り、下味をつける。\n"
            "2) テリヤキソースを作る。\n"
            "3) フライパンで鶏肉を焼き、塩こしょうする。\n"
            "4) ソースを加えて照りが出るまで絡める。\n"
            "5) 仕上げに白ごま、青ねぎを加える。\n"
        )

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Chicken teriyaki scaled to 1 serving.",
            instructions=instructions,
            servings=1,
            cook_time_minutes=20,
            total_calories=None,
            cuisine_type="Japanese",
        )
        db.session.add(recipe)
        db.session.commit()

        ingredients = [
            {"name": "chicken breast", "quantity": 225, "unit": "g"},
            {"name": "light soy sauce (marinade)", "quantity": 0.5, "unit": "tbsp"},
            {"name": "sesame oil (marinade)", "quantity": 0.25, "unit": "tbsp"},
            {"name": "salt (marinade)", "quantity": 0.25, "unit": "tsp"},
            {"name": "pepper (marinade)", "quantity": 0.25, "unit": "tsp"},

            {"name": "light brown sugar", "quantity": 1.5, "unit": "tbsp"},
            {"name": "light soy sauce (sauce)", "quantity": 1.5, "unit": "tbsp"},
            {"name": "sesame oil (sauce)", "quantity": 0.5, "unit": "tbsp"},
            {"name": "apple cider vinegar", "quantity": 0.5, "unit": "tsp"},
            {"name": "ginger (grated)", "quantity": 0.5, "unit": "tsp"},
            {"name": "garlic (grated)", "quantity": 0.5, "unit": "tsp"},
            {"name": "water", "quantity": 0.25, "unit": "cup"},
            {"name": "cornstarch", "quantity": 0.75, "unit": "tsp"},

            {"name": "salt (seasoning)", "quantity": 0.125, "unit": "tsp"},
            {"name": "pepper (seasoning)", "quantity": 0.125, "unit": "tsp"},
            {"name": "sesame seeds", "quantity": 0.5, "unit": "tsp"},
            {"name": "spring onion greens", "quantity": 1.0, "unit": "tbsp"},
        ]

        for item in ingredients:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=item["name"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                    calories=None,
                )
            )

        db.session.commit()
        print(f"Created recipe '{title}' with ingredients")
    
    #----------------------------
    #Japanese Curry with Chicken
    #----------------------------
    def create_japanese_curry_if_not_exists():
        title = "Japanese Curry with Chicken(1 serving)"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return
        instructions = (
            "EN:\n"
            "1) Cut chicken and vegetables into bite-sized pieces.\n"
            "2) Tenderize chicken with baking soda for 20 minutes, rinse and pat dry.\n"
            "3) Lightly brown the chicken.\n"
            "4) Simmer chicken and vegetables with water until tender.\n"
            "5) Add curry roux, ketchup, and Worcestershire sauce. Simmer until thick.\n"
            "6) Serve with rice.\n\n"
            "JP:\n"
            "1) 鶏肉と野菜を一口大に切る。\n"
            "2) 鶏肉に重曹をまぶし20分置き、洗い流す。\n"
            "3) 鶏肉を軽く焼く。\n"
            "4) 鍋で野菜と一緒に煮込む。\n"
            "5) カレールウ、ケチャップ、ウスターソースを加えてとろみが出るまで煮る。\n"
            "6) ご飯と一緒に盛り付ける。\n"
        )

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Japanese curry with chicken scaled to 1 serving.",
            instructions=instructions,
            servings=1,
            cook_time_minutes=45,
            total_calories=None,
            cuisine_type="Japanese",
        )
        db.session.add(recipe)
        db.session.commit()

        ingredients = [
            {"name": "chicken breast", "quantity": 170, "unit": "g"},
            {"name": "baking soda", "quantity": 1, "unit": "tsp"},
            {"name": "carrot", "quantity": 0.75, "unit": "pc"},
            {"name": "red bell pepper", "quantity": 0.25, "unit": "pc"},
            {"name": "onion", "quantity": 0.25, "unit": "pc"},
            {"name": "sweet potato", "quantity": 0.25, "unit": "pc"},
            {"name": "potato", "quantity": 0.25, "unit": "pc"},
            {"name": "Japanese curry roux (Golden Curry)", "quantity": 27.5, "unit": "g"},
            {"name": "ketchup", "quantity": 1.0, "unit": "tbsp"},
            {"name": "Worcestershire sauce", "quantity": 0.5, "unit": "tsp"},
            {"name": "water", "quantity": None, "unit": None},
            {"name": "cooked rice (serving)", "quantity": 1, "unit": "serving"},
        ]

        for item in ingredients:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=item["name"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                    calories=None,
                )
            )

        db.session.commit()
        print(f"Created recipe '{title}' with ingredients")

    #----------------------------
    #Japanese Teriyaki Chicken Pizza(1 serving)
    #----------------------------
    def create_teriyaki_chicken_pizza_if_not_exists():
        title = "Japanese Teriyaki Chicken Pizza (1 serving)"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return

        instructions = (
            "EN:\n"
            "1) Preheat oven to 220°C.\n"
            "2) Stretch pizza dough.\n"
            "3) Mix soy sauce, sugar, and sake.\n"
            "4) Cook chicken in oil until browned, add sauce and thicken.\n"
            "5) Spread mayonnaise on dough, add toppings.\n"
            "6) Bake for 10 minutes until cheese melts.\n\n"
            "JP:\n"
            "1) オーブンを220℃に予熱する。\n"
            "2) ピザ生地を伸ばす。\n"
            "3) 醤油・砂糖・酒を混ぜる。\n"
            "4) 鶏肉を焼き、タレを加えて煮詰める。\n"
            "5) マヨネーズと具材をのせる。\n"
            "6) 10分焼く。\n"
        )

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Japanese-style teriyaki chicken pizza scaled to 1 serving.",
            instructions=instructions,
            servings=1,
            cook_time_minutes=20,
            total_calories=None,
            cuisine_type="Japanese",
        )
        db.session.add(recipe)
        db.session.commit()

        ingredients = [
            {"name": "chicken thigh", "quantity": 100, "unit": "g"},
            {"name": "soy sauce", "quantity": 1.0, "unit": "tbsp"},
            {"name": "sugar", "quantity": 1.0, "unit": "tbsp"},
            {"name": "sake", "quantity": 1.0, "unit": "tbsp"},
            {"name": "oil", "quantity": 0.5, "unit": "tbsp"},
            {"name": "rice cake", "quantity": 25, "unit": "g"},
            {"name": "cheese", "quantity": 20, "unit": "g"},      # to taste
            {"name": "nori", "quantity": 1, "unit": "g"},        # to taste
            {"name": "mayonnaise", "quantity": 10, "unit": "g"}, # as needed
        ]

        for item in ingredients:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=item["name"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                    calories=None,
                )
            )

        db.session.commit()
        print(f"Created recipe '{title}'")
    
    #----------------------------
    #Japanese Yakitori
    #----------------------------
    def create_yakitori_if_not_exists():
        title = "Japanese Yakitori (1 serving)"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return

        instructions = (
            "EN:\n"
            "1) Cut chicken thighs and spring onions into 3 cm pieces.\n"
            "2) Thread chicken and onions onto skewers.\n"
            "3) Grill at maximum heat for 4 minutes.\n"
            "4) Brush with yakitori sauce and grill another 4 minutes until caramelized.\n\n"
            "JP:\n"
            "1) 鶏もも肉と長ねぎを3cm幅に切る。\n"
            "2) 串に交互に刺す。\n"
            "3) 強火で4分焼く。\n"
            "4) 焼き鳥のタレを塗り、さらに4分焼いて照りを出す。\n"
        )

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Japanese yakitori scaled to 1 serving.",
            instructions=instructions,
            servings=1,
            cook_time_minutes=30,
            total_calories=None,
            cuisine_type="Japanese",
        )
        db.session.add(recipe)
        db.session.commit()

        ingredients = [
            {"name": "chicken thigh", "quantity": 175, "unit": "g"},
            {"name": "spring onion greens", "quantity": 3, "unit": "pc"},
            {"name": "yakitori sauce", "quantity": 100, "unit": "ml"},
        ]

        for item in ingredients:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=item["name"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                    calories=None,
                )
            )

        db.session.commit()
        print(f"Created recipe '{title}'")

    #----------------------------
    #Oyakodon
    #---------------------------
    def create_oyakodon_if_not_exists():
        title = "Oyakodon(1 serving)"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return
        instructions = (
            "EN:\n"
            "1) Cook white rice.\n"
            "2) Cut chicken breast into small cubes and slice onion.\n"
            "3) Mix soy sauce with water.\n"
            "4) Lightly beat eggs.\n"
            "5) Heat pan with olive oil, cook chicken, set aside.\n"
            "6) Cook onion with sauce until soft.\n"
            "7) Add chicken back, pour eggs in two stages.\n"
            "8) Serve chicken and egg mixture over rice.\n\n"
            "JP:\n"
            "1) ご飯を炊く。\n"
            "2) 鶏むね肉を小さく切り、玉ねぎを薄切りにする。\n"
            "3) 醤油と水を混ぜる。\n"
            "4) 卵を軽く溶く。\n"
            "5) フライパンで鶏肉を焼き、一度取り出す。\n"
            "6) 玉ねぎとタレを煮る。\n"
            "7) 鶏肉を戻し、卵を2回に分けて加える。\n"
            "8) ご飯の上にのせる。\n"
        )

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Japanese oyakodon scaled to 1 serving.",
            instructions=instructions,
            servings=1,
            cook_time_minutes=30,
            total_calories=None,
            cuisine_type="Japanese",
        )
        db.session.add(recipe)
        db.session.commit()

        ingredients = [
            {"name": "white rice", "quantity": 150, "unit": "g"},
            {"name": "chicken breast", "quantity": 150, "unit": "g"},
            {"name": "onion", "quantity": 0.17, "unit": "pc"},   # 1/6 onion
            {"name": "olive oil", "quantity": 2, "unit": "tsp"},
            {"name": "egg", "quantity": 2, "unit": "pc"},
            {"name": "soy sauce", "quantity": 13, "unit": "ml"},
            {"name": "spring onion greens", "quantity": None, "unit": None},  # optional
        ]

        for item in ingredients:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=item["name"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                    calories=None,
                )
            )

        db.session.commit()
        print(f"Created recipe '{title}'")

    # =========================
    # Turnip & Chicken Miso Soup (1 serving)
    # =========================
    def create_turnip_chicken_miso_soup_if_not_exists():
        title = "Turnip & Chicken Miso Soup (1 serving)"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' already exists, skip.")
            return

        instructions = (
            "EN:\n"
            "1) Bring water to a boil and cook chicken (with bones) for 10–20 minutes.\n"
            "2) Stir-fry carrot, turnip, onion, and ginger with sesame oil for 5 minutes.\n"
            "3) Add vegetables and white wine to the pot and simmer for 20 minutes.\n"
            "4) Remove scum during cooking.\n"
            "5) Add tofu, lower heat, dissolve miso.\n"
            "6) Adjust taste, remove bones/ginger if desired, serve with scallions.\n\n"
            "JP:\n"
            "1) 鍋で湯を沸かし、鶏肉（骨付き）を10〜20分煮る。\n"
            "2) ごま油で人参・かぶ・玉ねぎ・生姜を5分炒める。\n"
            "3) 野菜と白ワインを加えて20分煮る。\n"
            "4) アクを取り除く。\n"
            "5) 豆腐を加え、弱火にして味噌を溶く。\n"
            "6) 味を調え、青ねぎを添えて盛る。\n"
        )

        recipe = Recipe(
            user_id=user.id,
            title=title,
            description="Japanese miso soup with turnip and chicken, scaled to 1 serving.",
            instructions=instructions,
            servings=1,
            cook_time_minutes=60,
            total_calories=None,
            cuisine_type="Japanese",
        )
        db.session.add(recipe)
        db.session.commit()

        ingredients = [
            {"name": "chicken thigh", "quantity": 85, "unit": "g"},
            {"name": "carrot", "quantity": 0.5, "unit": "pc"},
            {"name": "turnip", "quantity": 0.25, "unit": "pc"},
            {"name": "onion", "quantity": 0.25, "unit": "pc"},
            {"name": "ginger", "quantity": None, "unit": None},
            {"name": "firm tofu", "quantity": 50, "unit": "g"},
            {"name": "miso", "quantity": 1.0, "unit": "tbsp"},
            {"name": "white wine", "quantity": 30, "unit": "ml"},
            {"name": "spring onion greens", "quantity": 1.0, "unit": "pc"},
            {"name": "sesame oil", "quantity": 0.75, "unit": "tsp"},
        ]

        for item in ingredients:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=item["name"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                    calories=None,
                )
            )

        db.session.commit()
        print(f"Created recipe '{title}'")
    
    #--------------------------------
    #Healthy teriyaki chicken
    #--------------------------------
    def create_healthy_teriyaki_chicken_if_not_exists():
        title = "(1) Healthy Teriyaki Chicken / ヘルシー照り焼きチキン"

        instructions_text = (
            "EN:\n"
            "1. Pat chicken dry and place in a zip bag.\n"
            "2. Mix marinade and marinate 2h–overnight.\n"
            "3. Whisk sauce ingredients.\n"
            "4. Mix slurry (arrowroot + liquid).\n"
            "5. Pan-fry chicken 2–3 min per side until browned.\n"
            "6. Sauté garlic, add sauce, simmer ~3 min until thick.\n"
            "7. Return chicken, coat, garnish with green onion & sesame.\n\n"
            "JP:\n"
            "1. 鶏肉の水分を拭き、袋に入れる。\n"
            "2. マリネ液を作り2時間〜一晩漬ける。\n"
            "3. 照り焼きソースを混ぜる。\n"
            "4. 葛（または片栗）でスラリーを作る。\n"
            "5. フライパンで片面2〜3分ずつ焼く。\n"
            "6. にんにく→ソース投入→3分ほど煮詰める。\n"
            "7. 鶏肉を戻して絡め、ねぎ・ごまを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Healthy teriyaki chicken (marinated) (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 20
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Healthy teriyaki chicken (marinated) (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Savory-Sweet",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken thigh", 220, "g"),
            ("avocado oil", 1, "tsp"),
            ("coconut aminos", 1, "tbsp"),
            ("garlic", 1, "clove"),
            ("red pepper flakes", 0.25, "tsp"),
            ("oyster sauce", 1, "tbsp"),
            ("honey", 0.5, "tsp"),
            ("chili garlic sauce", 0.25, "tsp"),
            ("arrowroot powder", 0.25, "tsp"),
            ("sesame seeds", 0.25, "tsp"),
            ("spring onion greens", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #-----------------------------------------
    #Healthy Chicken Tender Yakitori
    #----------------------------------------
    def create_healthy_chicken_tender_yakitori_if_not_exists():
        title = "(2) Healthy Chicken Tender Yakitori / ささみ焼き鳥"

        instructions_text = (
            "EN:\n"
            "1. Cut each tender into 4 pieces.\n"
            "2. Skewer the pieces.\n"
            "3. Season with salt & pepper.\n"
            "4. Pan-fry over medium.\n"
            "5. Flip, cover ~3 min.\n"
            "6. Uncover and brown.\n"
            "7. Simmer sauce ~5 min.\n"
            "8. Pour sauce and serve.\n\n"
            "JP:\n"
            "1. ささみを4等分。\n"
            "2. 串に刺す。\n"
            "3. 塩こしょう。\n"
            "4. 中火で焼く。\n"
            "5. 返して蓋をして3分。\n"
            "6. 蓋を外して焼き色。\n"
            "7. タレを5分ほど煮詰める。\n"
            "8. タレをかけて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Simple yakitori-style chicken tenders (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 20
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Simple yakitori-style chicken tenders (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Savory-Sweet",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken tender", 200, "g"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("oil", 1, "tsp"),
            ("soy sauce", 1.5, "tbsp"),
            ("mirin", 1.5, "tbsp"),
            ("raw cane sugar", 1, "tbsp"),
            ("garlic", 0.5, "tsp"),  # grated/ tube
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #----------------------------------------
    #LG's Tortila Sushi
    #--------------------------------------
    def create_lg_tortilla_sushi_if_not_exists():
        title = "(3) LG's Tortilla Sushi / トルティーヤ寿司"

        instructions_text = (
            "EN:\n"
            "1. Put nori on bamboo mat and top with tortilla.\n"
            "2. Add carrot & cucumber strips + leftover protein.\n"
            "3. Add dressing (relish/mayo + mustard/wasabi).\n"
            "4. Roll firmly.\n"
            "5. Slice and serve.\n\n"
            "JP:\n"
            "1. 巻きすに海苔→トルティーヤをのせる。\n"
            "2. にんじん・きゅうり・残り物の具をのせる。\n"
            "3. レリッシュ/マヨ＋マスタード/わさびを加える。\n"
            "4. しっかり巻く。\n"
            "5. 切って提供。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Tortilla sushi roll (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 5
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Tortilla sushi roll (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=5,
                taste_profile="Light",
                cuisine_type="Fusion",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("tortilla", 1, "pc"),
            ("nori", 1, "sheet"),
            ("carrot", 1, "pc"),
            ("cucumber", 1, "pc"),
            ("mayonnaise", 1, "tsp"),
            ("dijon mustard", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #------------------------------------------
    #Teriyaki Mayo Chicken Rice Bowl
    def create_teriyaki_mayo_chicken_rice_bowl_if_not_exists():
        title = "(4) Teriyaki Mayo Chicken Rice Bowl / 照りマヨ丼"

        instructions_text = (
            "EN:\n"
            "1. Mix sauce (mirin, sugar, soy sauce).\n"
            "2. Cook bite-size chicken in oil, add sauce, thicken.\n"
            "3. Serve over rice with nori, mayo, onion, sesame, egg.\n\n"
            "JP:\n"
            "1. みりん・砂糖・醤油を混ぜる。\n"
            "2. 鶏肉を焼き、タレを入れてとろみが出るまで。\n"
            "3. ご飯にのせ、海苔・マヨ・ねぎ・ごま・卵を添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Teriyaki mayo chicken rice bowl (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 15
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Teriyaki mayo chicken rice bowl (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=15,
                taste_profile="Savory-Sweet",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken breast", 180, "g"),
            ("salt", 1, "pinch"),
            ("oil", 0.5, "tsp"),
            ("white rice", 180, "g"),
            ("mayonnaise", 1, "tbsp"),
            ("nori", 0.5, "sheet"),
            ("spring onion greens", 1, "tbsp"),
            ("sesame seeds", 0.5, "tsp"),
            ("egg", 1, "pc"),
            ("mirin", 0.5, "tbsp"),
            ("sugar", 0.5, "tbsp"),
            ("soy sauce", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #---------------------------------------
    #Japanese Detox Vegetables Soup
    #---------------------------------------
    def create_japanese_detox_vegetable_soup_if_not_exists():
        title = "(5) Japanese Detox Vegetables Soup / デトックス野菜スープ"

        instructions_text = (
            "EN:\n"
            "1. Stir-fry ginger, then carrot/onion/celery.\n"
            "2. Add mushrooms.\n"
            "3. Add water + cabbage, then tomato + celery leaves.\n"
            "4. Add chicken stock cube and finish.\n\n"
            "JP:\n"
            "1. しょうが→にんじん/玉ねぎ/セロリを炒める。\n"
            "2. きのこを加える。\n"
            "3. 水・キャベツ→トマト・葉を加える。\n"
            "4. チキンスープの素で仕上げ。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Vegetable detox soup (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 30
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Vegetable detox soup (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=30,
                taste_profile="Light",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("ginger", 1, "tsp"),
            ("onion", 60, "g"),
            ("carrot", 60, "g"),
            ("celery", 40, "g"),
            ("shimeji mushroom", 60, "g"),
            ("maitake mushroom", 60, "g"),
            ("tomato", 120, "g"),
            ("cabbage", 80, "g"),
            ("water", 500, "ml"),
            ("chicken soup stock", 1, "cube"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #------------------------------------
    #Non-Fried Healthy Chicken karaage
    #------------------------------------
    def create_non_fried_healthy_chicken_karaage_if_not_exists():
        title = "(6) Non-Fried Healthy Chicken Karaage / 揚げない唐揚げ"

        instructions_text = (
            "EN:\n"
            "1. Mix seasoning ingredients.\n"
            "2. Cut chicken, marinate 30 min.\n"
            "3. Mix flour + starch, coat chicken.\n"
            "4. Place on lined tray.\n"
            "5. Bake at 250°C for 10–15 min.\n"
            "6. Serve with lemon.\n\n"
            "JP:\n"
            "1. 調味料を混ぜる。\n"
            "2. 鶏肉を切り、30分漬ける。\n"
            "3. 粉を混ぜて衣をつける。\n"
            "4. 天板に並べる。\n"
            "5. 250℃で10〜15分焼く。\n"
            "6. レモンを添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Baked (non-fried) chicken karaage (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 45
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Baked (non-fried) chicken karaage (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Savory",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken thigh", 200, "g"),
            ("ginger", 0.5, "tsp"),
            ("garlic", 1, "clove"),
            ("soy sauce", 1, "tbsp"),
            ("sake", 1, "tbsp"),
            ("flour", 1.5, "tbsp"),
            ("katakuriko (coating)", 1.5, "tbsp"),
            ("lemon", 0.5, "pc"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #---------------------------------
    #Chicken Soboro Don
    #---------------------------------
    def create_chicken_soboro_don_if_not_exists():
        title = "(7) Chicken Soboro Don / 鶏そぼろ丼"

        instructions_text = (
            "EN:\n"
            "1. Cook chicken mince with ginger.\n"
            "2. Add sugar/soy/mirin, cook until sauce is gone.\n"
            "3. Serve over rice with colorful toppings.\n\n"
            "JP:\n"
            "1. ひき肉＋しょうがを炒める。\n"
            "2. 砂糖・醤油・みりんを入れ、汁気がなくなるまで。\n"
            "3. ご飯にのせ、彩りの具を添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Chicken soboro over rice (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 20
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Chicken soboro over rice (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Savory-Sweet",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken mince", 200, "g"),
            ("ginger", 0.5, "tsp"),
            ("salt", 1, "pinch"),
            ("sugar", 1, "tbsp"),
            ("soy sauce", 2, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("oil", 1, "tsp"),
            ("white rice", 180, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #----------------------------------
    #Chicken Ball Stew(Japanese Nabe)
    #----------------------------------
    def create_chicken_ball_nabe_if_not_exists():
        title = "(8) Chicken Ball Stew (Japanese Nabe) / 鶏団子鍋"

        instructions_text = (
            "EN:\n"
            "1. Mix minced chicken with chopped vegetables, eggs, and seasonings.\n"
            "2. Boil carrot, then add onion/leek/mushroom and bouillon.\n"
            "3. Drop chicken balls, cook ~10 min.\n"
            "4. Add miso and Chinese cabbage, cook until soft.\n\n"
            "JP:\n"
            "1. ひき肉＋野菜＋卵＋調味料を混ぜ、団子だねを作る。\n"
            "2. 鍋でにんじん→玉ねぎ/ねぎ/きのこ＋だしを煮る。\n"
            "3. 団子を落として10分煮る。\n"
            "4. 味噌と白菜を加え、柔らかくなるまで。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Chicken meatball nabe (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 50
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Chicken meatball nabe (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=50,
                taste_profile="Savory",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("minced chicken", 200, "g"),
            ("onion", 60, "g"),
            ("carrot", 60, "g"),
            ("leek", 60, "g"),
            ("ginger", 1, "tsp"),
            ("sesame oil", 1, "tsp"),
            ("egg", 1, "pc"),
            ("soy sauce", 1, "tbsp"),
            ("salt", 0.25, "tsp"),
            ("mushroom", 60, "g"),
            ("chinese cabbage", 120, "g"),
            ("fish bouillon", 0.5, "tsp"),
            ("miso", 1, "tbsp"),
            ("water", 500, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Chinese BBQ Chicken Marinade (normal style)
    # =========================
    def create_chinese_bbq_chicken_if_not_exists():
        title = "Chinese BBQ Chicken Marinade / 中華風BBQチキン"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        # ✅ exists -> update (don't return)
        if recipe:
            print(f"Recipe '{title}' exists -> updating ingredients & cook_time")
            recipe.cook_time_minutes = 45
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Chinese style BBQ chicken marinade (1 serving)",
                instructions=(...),
                servings=1,
                cook_time_minutes=45,
                taste_profile="Sweet-Spicy",
                cuisine_type="Chinese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ✅ IMPORTANT: if recipe existed, we still need recipe.id
        db.session.flush()

        # ✅ delete old ingredients for this recipe to avoid duplicates
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("Hoisin sauce / 海鮮醤", 0.04, "cup"),
            ("Oyster sauce / オイスターソース", 0.33, "tbsp"),
            ("Honey / はちみつ", 0.33, "tbsp"),
            ("Mirin / みりん", 0.04, "cup"),
            ("Soy sauce / しょうゆ", 0.04, "cup"),
            ("Beet juice / ビーツジュース", 0.08, "cup"),
            ("Salt / 塩", 0.02, "tsp"),
            ("Garlic powder / ガーリックパウダー", 0.17, "tsp"),
            ("Brown sugar / 黒砂糖", 0.33, "tbsp"),
            ("Cinnamon / シナモン", 0.08, "tsp"),
            ("Ground ginger / しょうが粉", 0.17, "tsp"),
            ("Cayenne pepper / カイエンペッパー", 0.25, "tsp"),
            ("chicken breast", 200, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated recipe '{title}'")

    # =========================
    # Chinese Cabbage Stir-fry (1 serving)
    # =========================
    def create_chinese_cabbage_stirfry_if_not_exists():
        title = "Chinese Cabbage Stir-fry / 白菜炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        # exists -> update mode (skip မလုပ်)
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.cook_time_minutes = 15
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Chinese style stir-fried cabbage with chicken (1 serving)",
                instructions=(
                    "EN:\n"
                    "1. Cut vegetables into small pieces.\n"
                    "2. Cut chicken and season with five spice and chicken spice.\n"
                    "3. Stir-fry chicken with oil for about 7 minutes. Remove and set aside.\n"
                    "4. Stir-fry onion, garlic and pepper for about 5 minutes.\n"
                    "5. Add cabbage and chicken stock. Cook about 5 minutes and add sauces.\n"
                    "6. Add chicken and cashew nuts. Cook about 2 minutes.\n"
                    "7. Serve.\n\n"
                    "JP:\n"
                    "1. 野菜を小さく切る。\n"
                    "2. 鶏肉を切り、五香粉とチキンスパイスで下味をつける。\n"
                    "3. 油で鶏肉を約7分炒め、一度取り出す。\n"
                    "4. 玉ねぎ・にんにく・ピーマンを約5分炒める。\n"
                    "5. 白菜とチキンストックを加え約5分、ソースを加える。\n"
                    "6. 鶏肉とカシューナッツを戻し約2分炒める。\n"
                    "7. 盛り付けて完成。"
                ),
                servings=1,
                cook_time_minutes=15,   # ✅ doc と一致
                taste_profile="Savory",
                cuisine_type="Chinese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # 既存 ingredients を削除（update 対応）
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (doc: 2 servings → here: 1 serving) ----
        items = [
            ("chinese cabbage", 0.25, "head"),
            ("bell pepper", 0.5, "pc"),
            ("onion", 0.5, "pc"),
            ("garlic", 0.5, "clove"),

            ("oyster sauce", 1, "tbsp"),
            ("ketjap manis", 1, "tbsp"),
            ("fish sauce", 0.5, "tbsp"),

            ("chicken breast", 125, "g"),
            ("chicken stock", 0.25, "cup"),

            ("five spice", 0.5, "tbsp"),
            ("chicken spice", 0.5, "tbsp"),

            ("cashew nuts", 15, "g"),
            ("oil", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}'")

    # =========================
    # Chinese Lemon Chicken (1 serving)
    # =========================
    def create_chinese_lemon_chicken_if_not_exists():
        title = "Chinese Lemon Chicken / 中華風レモンチキン"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        # exists -> update mode
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.cook_time_minutes = 45
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy fried chicken with sweet lemon sauce (1 serving)",
                instructions=(
                    "EN:\n"
                    "1. Cut chicken into medium pieces and marinate with soy sauce, salt, pepper and cumin overnight.\n"
                    "2. Add eggs and flour, mix well and rest in fridge for 15–20 minutes.\n"
                    "3. Heat oil and deep-fry chicken until golden. Set aside.\n"
                    "4. For sauce, heat oil, add lemon zest, stock, sugar, salt and honey.\n"
                    "5. Add lemon slices and simmer about 30 minutes.\n"
                    "6. Remove lemon slices, thicken sauce with flour slurry.\n"
                    "7. Add sesame seeds and pour sauce over chicken.\n\n"
                    "JP:\n"
                    "1. 鶏肉を切り、醤油・塩・胡椒・クミンで一晩漬け込む。\n"
                    "2. 卵と小麦粉を加えて混ぜ、15〜20分冷蔵庫で休ませる。\n"
                    "3. 油で鶏肉を揚げ、取り出しておく。\n"
                    "4. 小鍋で油・レモン皮・ストック・砂糖・塩・はちみつを加える。\n"
                    "5. レモンスライスを入れ約30分煮る。\n"
                    "6. レモンを取り出し、水溶き小麦粉でとろみをつける。\n"
                    "7. ごまを加え、鶏肉にソースをかける。"
                ),
                servings=1,
                cook_time_minutes=45,   # ✅ real cooking time
                taste_profile="Sweet-Sour",
                cuisine_type="Chinese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: delete old ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            # Chicken (2–3 breasts for 4 people → ~200g per serving)
            ("chicken breast", 200, "g"),

            # Marinade
            ("soy sauce", 1, "tbsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.5, "tsp"),
            ("cumin", 0.25, "tsp"),

            # Batter
            ("egg", 0.5, "pc"),
            ("flour", 0.25, "cup"),

            # Frying
            ("oil", 1.5, "tbsp"),

            # Lemon sauce
            ("lemon zest", 0.5, "tsp"),
            ("lemon", 0.5, "pc"),
            ("honey", 0.5, "tbsp"),
            ("sugar", 0.5, "tbsp"),
            ("chicken stock", 0.25, "cup"),

            # Finish
            ("sesame seeds", 0.5, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}'")

    # =========================
    # Chinese Noodle Soup (1 serving)
    # =========================
    def create_chinese_noodle_soup_if_not_exists():
        title = "Chinese Noodle Soup / 中華風ヌードルスープ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        # exists -> update mode
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.cook_time_minutes = 15
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Simple Chinese noodle soup with meat and vegetables (1 serving)",
                instructions=(
                    "EN:\n"
                    "1. Cook noodles, then drain and rinse under cold water.\n"
                    "2. Bring stock to a boil. Add beef base (if using), salt, pepper, and shredded meat.\n"
                    "3. Add green vegetables and cook for about 30 seconds.\n"
                    "4. Place noodles in a bowl, pour soup over them, and garnish with scallions.\n"
                    "5. Add chili oil if desired and serve hot.\n\n"
                    "JP:\n"
                    "1. 麺を茹で、水で洗って水気を切る。\n"
                    "2. スープを沸かし、ビーフベース（任意）、塩・胡椒、ほぐした肉を加える。\n"
                    "3. 青菜を加え、約30秒加熱する。\n"
                    "4. 器に麺を入れ、スープを注ぎ、青ねぎを添える。\n"
                    "5. お好みでラー油をかけて完成。"
                ),
                servings=1,
                cook_time_minutes=15,   # ✅ doc と一致
                taste_profile="Light-Savory",
                cuisine_type="Chinese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (2 servings → 1 serving) ----
        items = [
            ("noodles", 150, "g"),                 # 300g / 2
            ("chicken stock", 3, "cup"),           # 6 cups / 2
            ("chicken breast", 50, "g"),            # 1 cup shredded / 2 (approx)
            ("beef base", 0.5, "tbsp"),             # optional
            ("green vegetables", 0.5, "cup"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("scallions", 1, "tbsp"),
            ("chili oil", 0.5, "tsp"),              # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}'")

    # =========================
    # Chinese Stir Fry Chicken Hearts (1 serving)
    # =========================
    def create_chinese_stir_fry_chicken_hearts_if_not_exists():
        title = "Chinese Stir Fry Chicken Hearts / 中華風鶏ハツ炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        # exists -> update mode
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.cook_time_minutes = 30
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Spicy Chinese-style stir-fried chicken hearts (1 serving)",
                instructions=(
                    "EN:\n"
                    "1. Trim fat from chicken hearts.\n"
                    "2. Bring water to a boil with ginger, scallions and cooking wine.\n"
                    "3. Blanch chicken hearts for 2 minutes, then rinse with cold water.\n"
                    "4. Dice garlic and preserved vegetables.\n"
                    "5. Heat oil in a wok, add jalapeño, garlic and chili paste until fragrant.\n"
                    "6. Add chicken hearts and stir-fry on medium-high heat for 3 minutes.\n"
                    "7. Add soy sauce, oyster sauce, Shaoxing wine, black vinegar, sugar and white pepper.\n"
                    "8. Stir-fry for another 2 minutes and serve.\n\n"
                    "JP:\n"
                    "1. 鶏ハツの余分な脂を取り除く。\n"
                    "2. 鍋に湯を沸かし、しょうが・青ねぎ・料理酒を加える。\n"
                    "3. 鶏ハツを2分ほど下茹でし、冷水で洗う。\n"
                    "4. にんにくと搾菜（漬物）を刻む。\n"
                    "5. 中華鍋で油を熱し、ハラペーニョ・にんにく・辣椒醤を炒める。\n"
                    "6. 鶏ハツを加えて強め中火で3分炒める。\n"
                    "7. 醤油・オイスターソース・紹興酒・黒酢・砂糖・白胡椒を加える。\n"
                    "8. さらに2分炒めて完成。"
                ),
                servings=1,
                cook_time_minutes=30,   # ✅ doc と一致
                taste_profile="Spicy-Savory",
                cuisine_type="Chinese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (2 people → 1 serving) ----
        items = [
            ("chicken hearts", 113, "g"),            # 1/2 lb ≈ 226g → /2
            ("preserved vegetables", 50, "g"),       # 100g / 2
            ("garlic chili paste", 0.5, "tbsp"),
            ("soy sauce", 0.5, "tbsp"),
            ("oyster sauce", 0.5, "tbsp"),
            ("black vinegar", 0.25, "tbsp"),
            ("shaoxing wine", 0.25, "tbsp"),
            ("sugar", 0.25, "tsp"),
            ("white pepper", 0.125, "tsp"),
            ("garlic", 2.5, "clove"),                # 5 cloves / 2
            ("jalapeno", 0.5, "pc"),
            ("oil", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}'")

    # =========================
    # Chinese-Style Chicken and Eggplant (1 serving)
    # =========================
    def create_chinese_chicken_eggplant_if_not_exists():
        title = "Chinese-Style Chicken and Eggplant / 中華風鶏肉とナス炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.cook_time_minutes = 30
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Chinese-style stir-fried chicken and eggplant (1 serving)",
                instructions=(
                    "EN:\n"
                    "1. Cut chicken into bite-size pieces.\n"
                    "2. Cut eggplant and vegetables.\n"
                    "3. Heat oil and stir-fry chicken until cooked.\n"
                    "4. Add eggplant and vegetables, stir-fry until soft.\n"
                    "5. Add sauce and cook until well coated.\n\n"
                    "JP:\n"
                    "1. 鶏肉を一口大に切る。\n"
                    "2. ナスと野菜を切る。\n"
                    "3. 油で鶏肉を炒めて火を通す。\n"
                    "4. ナスと野菜を加えて炒める。\n"
                    "5. 調味料を加えて全体を絡める。"
                ),
                servings=1,
                cook_time_minutes=30,
                taste_profile="Savory",
                cuisine_type="Chinese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # remove old ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken breast", 200, "g"),
            ("eggplant", 150, "g"),
            ("onion", 50, "g"),
            ("bell pepper", 50, "g"),
            ("soy sauce", 1, "tbsp"),
            ("oyster sauce", 1, "tbsp"),
            ("olive oil", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  FORCE total_calories (no NULL, no calc dependency)
        recipe.total_calories = 420

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=420")

    # =========================
    # Chicken Soup with Bitter Melon & Pineapple (1 serving)
    # =========================
    def create_chicken_soup_bitter_melon_pineapple_if_not_exists():
        title = "Chicken Soup with Bitter Melon & Pineapple / 苦瓜鳳梨雞湯"

        instructions_text = (
            "EN:\n"
            "1. Blanch chicken pieces in boiling water for 3 minutes.\n"
            "2. Cut bitter melon, pineapple and ginger.\n"
            "3. Put chicken, vegetables and water into a pot.\n"
            "4. Bring to boil, then simmer on low heat for 40 minutes.\n"
            "5. Season with salt and rice wine. Add wolfberries before serving.\n\n"
            "JP:\n"
            "1. 鶏肉を熱湯で3分ほど下茹でする。\n"
            "2. 苦瓜・パイナップル・生姜を切る。\n"
            "3. 鍋に鶏肉と野菜、水を入れる。\n"
            "4. 沸騰後、弱火で40分煮込む。\n"
            "5. 塩と米酒で味を整え、仕上げにクコの実を加える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Light Taiwanese chicken soup with bitter melon and pineapple (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 45
            recipe.taste_profile = "Light-Bitter"
            recipe.cuisine_type = "Taiwanese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Light Taiwanese chicken soup with bitter melon and pineapple (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Light-Bitter",
                cuisine_type="Taiwanese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken (with bone)", 250, "g"),
            ("bitter melon", 80, "g"),
            ("pineapple", 60, "g"),
            ("ginger", 10, "g"),
            ("salt", 1, "tsp"),
            ("rice wine", 1, "tbsp"),
            ("wolfberry", 5, "g"),
            ("water", 500, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 320

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=320")

    # =========================
    # Sweet & Spicy Chinese Chicken (1 serving)
    # =========================
    def create_sweet_spicy_chinese_chicken_if_not_exists():
        title = "Sweet & Spicy Chinese Chicken / 甘辛中華チキン"

        instructions_text = (
            "EN:\n"
            "1. Cut chicken into bite-sized pieces.\n"
            "2. Prepare egg wash and seasoned flour.\n"
            "3. Coat chicken with cornstarch, egg, then flour.\n"
            "4. Fry chicken until golden and crispy.\n"
            "5. Cook sweet & spicy sauce until slightly thick.\n"
            "6. Toss fried chicken in sauce and cook briefly.\n"
            "7. Serve over rice, garnish with sesame seeds and green onion.\n\n"
            "JP:\n"
            "1. 鶏肉を一口大に切る。\n"
            "2. 卵液と味付けした粉を用意する。\n"
            "3. 片栗粉→卵→粉の順で衣をつける。\n"
            "4. カリッとするまで揚げる。\n"
            "5. 甘辛ソースを作り軽く煮詰める。\n"
            "6. 揚げた鶏肉をソースに絡める。\n"
            "7. ご飯にのせ、白ごま・青ねぎを添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Crispy fried chicken tossed in sweet & spicy Chinese-style sauce (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 45
            recipe.taste_profile = "Sweet-Spicy"
            recipe.cuisine_type = "Chinese"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy fried chicken tossed in sweet & spicy Chinese-style sauce (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Sweet-Spicy",
                cuisine_type="Chinese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken breast", 200, "g"),
            ("egg", 1, "pc"),
            ("cornstarch", 2, "tbsp"),
            ("all-purpose flour", 3, "tbsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("garlic powder", 0.5, "tsp"),
            ("onion powder", 0.5, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("cayenne pepper", 0.25, "tsp"),
            ("oil", 2, "tbsp"),          # frying estimate
            ("sweet chili sauce", 2, "tbsp"),
            ("soy sauce", 1, "tbsp"),
            ("vinegar", 1, "tsp"),
            ("sugar", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 680

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=680")

    # =========================
    # Korean Chicken Bulgogi Kimbap (1 serving)
    # =========================
    def create_korean_chicken_bulgogi_kimbap_if_not_exists():
        title = "Korean Chicken Bulgogi Kimbap / 鶏プルコギキンパ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.cook_time_minutes = 70
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean-style chicken bulgogi kimbap (1 serving)",
                instructions=(
                    "EN:\n"
                    "1. Season hot rice with salt and sesame oil.\n"
                    "2. Prepare bulgogi marinade and marinate chicken.\n"
                    "3. Cook vegetables and chicken separately.\n"
                    "4. Assemble kimbap with rice and fillings.\n"
                    "5. Roll tightly, brush with sesame oil, and slice.\n\n"
                    "JP:\n"
                    "1. 温かいご飯に塩とごま油を混ぜる。\n"
                    "2. プルコギのタレを作り、鶏肉を漬ける。\n"
                    "3. 野菜と鶏肉をそれぞれ調理する。\n"
                    "4. ご飯と具材をのせて巻く。\n"
                    "5. ごま油を塗り、切り分ける。"
                ),
                servings=1,
                cook_time_minutes=70,
                taste_profile="Sweet-Savory",
                cuisine_type="Korean",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # remove old ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (2 servings → 1 serving) ----
        items = [
            ("roasted seaweed", 1, "sheet"),
            ("cooked rice", 1, "cup"),
            ("sesame oil", 0.5, "tsp"),
            ("garlic", 1, "clove"),
            ("chicken breast", 60, "g"),
            ("soy sauce", 1, "tsp"),
            ("white sugar", 0.5, "tbsp"),
            ("carrot", 0.25, "pc"),
            ("cucumber", 0.25, "pc"),
            ("water spinach", 0.5, "bowl"),
            ("pickled radish", 1, "stick"),
            ("canola oil", 2, "tbsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 480

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=480")

    # =========================
    # Korean-Style Roast Chicken Thighs (1 serving)
    # =========================
    def create_korean_roast_chicken_thighs_if_not_exists():
        title = "Korean-Style Roast Chicken Thighs / 韓国風ローストチキン（もも肉）"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.cook_time_minutes = 45
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Oven-roasted Korean-style chicken thighs (1 serving)",
                instructions=(
                    "EN:\n"
                    "1. Mix Korean-style marinade.\n"
                    "2. Marinate chicken thighs.\n"
                    "3. Roast in oven until golden and cooked through.\n"
                    "4. Rest briefly and serve.\n\n"
                    "JP:\n"
                    "1. 韓国風マリネを作る。\n"
                    "2. 鶏もも肉を漬け込む。\n"
                    "3. オーブンで焼き色が付くまで焼く。\n"
                    "4. 少し休ませて提供する。"
                ),
                servings=1,
                cook_time_minutes=45,
                taste_profile="Spicy-Savory",
                cuisine_type="Korean",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 220, "g"),
            ("soy sauce", 1, "tbsp"),
            ("gochujang", 0.5, "tbsp"),
            ("garlic", 1, "clove"),
            ("ginger", 5, "g"),
            ("honey", 0.5, "tbsp"),
            ("sesame oil", 0.5, "tbsp"),
            ("olive oil", 0.5, "tbsp"),
            ("black pepper", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 520

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=520")

    # =========================
    # Korean Fried Chicken (1 serving)
    # =========================
    def create_korean_fried_chicken_if_not_exists():
        title = "Korean Fried Chicken / 韓国風フライドチキン"

        instructions_text = (
            "EN:\n"
            "1. Season chicken.\n"
            "2. Coat with starch.\n"
            "3. Deep-fry until crispy.\n"
            "4. Toss with sauce if desired.\n\n"
            "JP:\n"
            "1. 鶏肉に下味をつける。\n"
            "2. 衣をまぶす。\n"
            "3. カリッと揚げる。\n"
            "4. ソースを絡めてもよい。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Crispy Korean-style fried chicken (1 serving)"
            recipe.instructions = instructions_text      # ✅ THIS LINE FIXES YOUR PROBLEM
            recipe.servings = 1
            recipe.cook_time_minutes = 40
            recipe.taste_profile = "Crispy-Spicy"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy Korean-style fried chicken (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=40,
                taste_profile="Crispy-Spicy",
                cuisine_type="Korean",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken thigh", 220, "g"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("garlic powder", 0.5, "tsp"),
            ("cornstarch", 0.5, "cup"),
            ("oil", 2, "tbsp"),
            ("gochujang", 0.5, "tbsp"),
            ("honey", 0.5, "tbsp"),
            ("soy sauce", 0.5, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        recipe.total_calories = 620
        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=620")

    # =========================
    # Spicy Korean Chicken Hot Pot (Daktoritang) (1 serving)
    # =========================
    def create_spicy_korean_chicken_hot_pot_if_not_exists():
        title = "Spicy Korean Chicken Hot Pot (Daktoritang) / タッコリタン（辛い鶏鍋）"

        instructions_text = (
            "EN:\n"
            "1. Cut chicken and vegetables.\n"
            "2. Make spicy sauce (gochujang, gochugaru, soy sauce, garlic, sugar).\n"
            "3. Put chicken, potatoes, onion and water/stock in a pot and boil.\n"
            "4. Add sauce and simmer until chicken is cooked and potatoes are tender.\n"
            "5. Add carrot and green onion near the end.\n"
            "6. Taste and adjust saltiness/spiciness. Serve hot.\n\n"
            "JP:\n"
            "1. 鶏肉と野菜を切る。\n"
            "2. コチュジャン・粉唐辛子・醤油・にんにく・砂糖で辛ダレを作る。\n"
            "3. 鶏肉・じゃがいも・玉ねぎ・水（またはだし）を鍋に入れて煮立てる。\n"
            "4. タレを加え、鶏肉に火が通り、じゃがいもが柔らかくなるまで煮る。\n"
            "5. 仕上げににんじん・青ねぎを加える。\n"
            "6. 味を整えて熱々を食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Spicy Korean chicken stew (Daktoritang) (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 55
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Spicy Korean chicken stew (Daktoritang) (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=55,
                taste_profile="Spicy-Savory",
                cuisine_type="Korean",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 220, "g"),
            ("potato", 120, "g"),
            ("carrot", 50, "g"),
            ("onion", 80, "g"),
            ("garlic", 2, "clove"),
            ("soy sauce", 1, "tbsp"),
            ("gochujang", 0.75, "tbsp"),
            ("gochugaru", 0.75, "tbsp"),
            ("sugar", 0.5, "tsp"),
            ("sesame oil", 0.5, "tsp"),
            ("water", 2, "cup"),
            ("spring onion greens", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 520

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=520")

    # =========================
    # Dak Galbi (Korean Spicy Chicken) (1 serving)
    # =========================
    def create_dak_galbi_if_not_exists():
        title = "Dak Galbi (Korean Spicy Chicken) / タッカルビ（韓国風辛鶏炒め）"

        instructions_text = (
            "EN:\n"
            "1. Cut chicken and vegetables into bite-size pieces.\n"
            "2. Mix spicy sauce (gochujang, gochugaru, soy sauce, sugar, garlic, sesame oil).\n"
            "3. Marinate chicken briefly in the sauce.\n"
            "4. Heat a pan, stir-fry chicken until mostly cooked.\n"
            "5. Add cabbage, onion, and sweet potato; stir-fry until tender.\n"
            "6. Add rice cakes near the end and cook until coated.\n"
            "7. Taste and adjust. Serve hot.\n\n"
            "JP:\n"
            "1. 鶏肉と野菜を食べやすい大きさに切る。\n"
            "2. コチュジャン・粉唐辛子・醤油・砂糖・にんにく・ごま油でタレを作る。\n"
            "3. 鶏肉にタレを絡めて少し置く。\n"
            "4. フライパンで鶏肉を炒め、8割ほど火を通す。\n"
            "5. キャベツ・玉ねぎ・さつまいもを加えて炒める。\n"
            "6. 仕上げにトッポギ（餅）を加え、全体に絡める。\n"
            "7. 味を整えて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Korean spicy stir-fried chicken (Dak Galbi) (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 35
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean spicy stir-fried chicken (Dak Galbi) (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=35,
                taste_profile="Spicy-Savory",
                cuisine_type="Korean",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 220, "g"),
            ("cabbage", 120, "g"),
            ("onion", 60, "g"),
            ("sweet potato", 120, "g"),
            ("rice cake", 80, "g"),
            ("gochujang", 1, "tbsp"),
            ("gochugaru", 1, "tbsp"),
            ("soy sauce", 1, "tbsp"),
            ("sugar", 0.5, "tbsp"),
            ("garlic", 2, "clove"),
            ("sesame oil", 1, "tsp"),
            ("oil", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 650

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=650")

    # =========================
    # Korean Style Sweet & Sour Chicken (1 serving)
    # =========================
    def create_korean_sweet_sour_chicken_if_not_exists():
        title = "Korean Style Sweet & Sour Chicken / 韓国風スイート＆サワーチキン"

        instructions_text = (
            "EN:\n"
            "1. Cut chicken into bite-size pieces and season lightly.\n"
            "2. Coat chicken with starch and fry until crispy.\n"
            "3. Make sweet & sour sauce (ketchup, sugar, vinegar, soy sauce, water).\n"
            "4. Simmer sauce until slightly thick.\n"
            "5. Toss fried chicken in sauce quickly.\n"
            "6. Serve hot.\n\n"
            "JP:\n"
            "1. 鶏肉を一口大に切り、軽く下味をつける。\n"
            "2. 片栗粉をまぶしてカリッと揚げる。\n"
            "3. ケチャップ・砂糖・酢・醤油・水で甘酢だれを作る。\n"
            "4. 少しとろみが出るまで煮詰める。\n"
            "5. 揚げた鶏肉に手早く絡める。\n"
            "6. 熱いうちに食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Crispy chicken tossed in Korean-style sweet & sour sauce (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 35
            recipe.taste_profile = "Sweet-Sour"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy chicken tossed in Korean-style sweet & sour sauce (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=35,
                taste_profile="Sweet-Sour",
                cuisine_type="Korean",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 220, "g"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("katakuriko (coating)", 0.5, "cup"),   # starch coating
            ("oil", 2, "tbsp"),                     # frying (estimate)
            ("ketchup", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("vinegar", 1, "tbsp"),
            ("soy sauce", 0.5, "tbsp"),
            ("water", 3, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 630

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=630")

    # =========================
    # Korean Spicy Chicken Stew (1 serving)
    # =========================
    def create_korean_spicy_chicken_stew_if_not_exists():
        title = "Korean Spicy Chicken Stew / 韓国風スパイシーチキンシチュー"

        instructions_text = (
            "EN:\n"
            "1. Cut chicken and vegetables.\n"
            "2. Make spicy sauce (gochujang, gochugaru, soy sauce, garlic, sugar).\n"
            "3. Put chicken and vegetables in a pot with water/stock.\n"
            "4. Add sauce and simmer until chicken is fully cooked.\n"
            "5. Taste and adjust seasoning. Serve hot.\n\n"
            "JP:\n"
            "1. 鶏肉と野菜を切る。\n"
            "2. コチュジャン・粉唐辛子・醤油・にんにく・砂糖でタレを作る。\n"
            "3. 鶏肉と野菜を鍋に入れ、水（またはだし）を加える。\n"
            "4. タレを入れて煮込み、鶏肉にしっかり火を通す。\n"
            "5. 味を整えて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Korean spicy chicken stew (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 55
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean spicy chicken stew (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=55,
                taste_profile="Spicy-Savory",
                cuisine_type="Korean",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 220, "g"),
            ("potato", 120, "g"),
            ("carrot", 50, "g"),
            ("onion", 80, "g"),
            ("garlic", 2, "clove"),
            ("soy sauce", 1, "tbsp"),
            ("gochujang", 0.75, "tbsp"),
            ("gochugaru", 0.75, "tbsp"),
            ("sugar", 0.5, "tsp"),
            ("sesame oil", 0.5, "tsp"),
            ("water", 2, "cup"),
            ("spring onion greens", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 520

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=520")

    # =========================
    # Korean Chicken Legs (1 serving)
    # =========================
    def create_korean_chicken_legs_if_not_exists():
        title = "Korean Chicken Legs / 韓国風チキンレッグ"

        instructions_text = (
            "EN:\n"
            "1. Pat chicken legs dry and season lightly.\n"
            "2. Mix Korean-style marinade (gochujang, soy sauce, garlic, honey, sesame oil).\n"
            "3. Coat chicken legs with marinade and rest.\n"
            "4. Bake or roast until cooked through and slightly caramelized.\n"
            "5. Rest briefly and serve.\n\n"
            "JP:\n"
            "1. チキンレッグの水分を拭き取り、軽く下味をつける。\n"
            "2. コチュジャン・醤油・にんにく・はちみつ・ごま油でタレを作る。\n"
            "3. タレを絡めて少し置く。\n"
            "4. オーブンで中まで火が通るまで焼く。\n"
            "5. 少し休ませて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Korean-style roasted chicken legs (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 50
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean-style roasted chicken legs (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=50,
                taste_profile="Spicy-Savory",
                cuisine_type="Korean",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken leg", 250, "g"),
            ("soy sauce", 1, "tbsp"),
            ("gochujang", 0.75, "tbsp"),
            ("garlic", 2, "clove"),
            ("honey", 0.5, "tbsp"),
            ("sesame oil", 1, "tsp"),
            ("olive oil", 0.5, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("salt", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 560

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=560")

    # =========================
    # Korean Bibimbap (with Chicken) (1 serving)
    # =========================
    def create_korean_bibimbap_with_chicken_if_not_exists():
        title = "Korean Bibimbap (with Chicken) / 鶏肉ビビンバ"

        instructions_text = (
            "EN:\n"
            "1. Cook rice and prepare vegetables (spinach, carrot, bean sprouts, etc.).\n"
            "2. Season vegetables lightly (salt, sesame oil).\n"
            "3. Cook chicken with a little soy sauce and garlic.\n"
            "4. Fry an egg (optional).\n"
            "5. Assemble bowl: rice + vegetables + chicken + egg.\n"
            "6. Add gochujang and mix well before eating.\n\n"
            "JP:\n"
            "1. ご飯を炊き、野菜（ほうれん草・にんじん・もやし等）を用意する。\n"
            "2. 野菜に塩とごま油で軽く味付けする。\n"
            "3. 鶏肉を醤油とにんにくで炒める。\n"
            "4. 卵を焼く（任意）。\n"
            "5. 丼にご飯→野菜→鶏肉→卵の順にのせる。\n"
            "6. コチュジャンを加え、よく混ぜて食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Korean bibimbap bowl with chicken (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 35
            recipe.taste_profile = "Savory-Spicy"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean bibimbap bowl with chicken (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=35,
                taste_profile="Savory-Spicy",
                cuisine_type="Korean",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("white rice", 180, "g"),          # cooked rice
            ("chicken breast", 120, "g"),
            ("spinach", 60, "g"),
            ("carrot", 50, "g"),
            ("bean sprouts", 80, "g"),
            ("sesame oil", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("garlic", 1, "clove"),
            ("gochujang", 1, "tbsp"),
            ("egg", 1, "pc"),                  # optional but included
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 620

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=620")

    # =========================
    # Korean Chicken Wings (Bonchon-alike) (1 serving)
    # =========================
    def create_korean_chicken_wings_bonchon_if_not_exists():
        title = "Korean Chicken Wings (Bonchon-alike) / 韓国風チキンウィング（ボンチョン風）"

        instructions_text = (
            "EN:\n"
            "1. Pat chicken wings dry and lightly season with salt and pepper.\n"
            "2. Coat wings lightly with starch.\n"
            "3. Fry wings until crispy and cooked through.\n"
            "4. Make garlic-soy glaze (soy sauce, garlic, sugar, honey).\n"
            "5. Toss fried wings quickly in the glaze.\n"
            "6. Sprinkle sesame seeds and serve hot.\n\n"
            "JP:\n"
            "1. 手羽先の水分を拭き取り、塩・胡椒で軽く下味をつける。\n"
            "2. 薄く片栗粉をまぶす。\n"
            "3. カリッとするまで揚げる。\n"
            "4. 醤油・にんにく・砂糖・はちみつでタレを作る。\n"
            "5. 揚げた手羽先に手早く絡める。\n"
            "6. ごまを振って完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            #print(f\"Recipe '{title}' exists -> updating\")
            recipe.description = "Crispy Korean-style chicken wings with garlic soy glaze (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 40
            recipe.taste_profile = "Savory-Sweet"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy Korean-style chicken wings with garlic soy glaze (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=40,
                taste_profile="Savory-Sweet",
                cuisine_type="Korean",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken wings", 300, "g"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("katakuriko (coating)", 0.33, "cup"),
            ("oil", 2, "tbsp"),
            ("soy sauce", 1, "tbsp"),
            ("garlic", 2, "clove"),
            ("sugar", 1, "tsp"),
            ("honey", 1, "tsp"),
            ("sesame seeds", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  force kcal (avoid NULL)
        recipe.total_calories = 640

        db.session.commit()
        print(f"Created/Updated recipe '{title}' with total_calories=640")

    # =========================
    # (15) Boiled Chicken with Korean Dressing (1 serving)
    # =========================
    def create_boiled_chicken_korean_dressing_if_not_exists():
        title = "(15) Boiled Chicken with Korean Dressing / 蒸し鶏の韓国風だれ"

        instructions_text = (
            "EN:\n"
            "1. Bring water to a gentle boil and cook chicken until done.\n"
            "2. Cool slightly and slice/shred chicken.\n"
            "3. Mix Korean dressing ingredients.\n"
            "4. Pour dressing over chicken and serve (with salad or rice).\n\n"
            "JP:\n"
            "1. お湯で鶏肉を火が通るまで茹でる。\n"
            "2. 少し冷まして、食べやすく裂く/切る。\n"
            "3. 韓国風だれを混ぜる。\n"
            "4. たれをかけて完成（サラダやご飯と一緒に）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Boiled chicken served with Korean-style dressing (1 serving)"
            recipe.instructions = instructions_text           # ✅ update時も必ず上書き
            recipe.servings = 1
            recipe.cook_time_minutes = 20
            recipe.taste_profile = "Savory-Spicy"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Boiled chicken served with Korean-style dressing (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Savory-Spicy",
                cuisine_type="Korean",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients then add new ones
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcalはここでは入れない（後で calc_calories.py で計算）
        items = [
            ("chicken breast", 200, "g"),
            ("soy sauce", 1, "tbsp"),
            ("vinegar", 1, "tbsp"),
            ("sesame oil", 1, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("garlic", 1, "clove"),
            ("spring onion greens", 1, "tbsp"),
            ("sesame seeds", 0.5, "tsp"),
            ("gochugaru", 0.5, "tsp"),  # optional spice
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (16) Super Simple & Authentic Chicken Ginseng Soup (1 serving)
    # =========================
    def create_chicken_ginseng_soup_if_not_exists():
        title = "(16) Super Simple & Authentic Chicken Ginseng Soup / 参鶏湯（サムゲタン）"

        instructions_text = (
            "EN:\n"
            "1. Rinse chicken and soak rice briefly.\n"
            "2. Stuff chicken with rice, garlic, jujube, and ginseng (or add to pot).\n"
            "3. Add water and simmer until chicken is very tender.\n"
            "4. Season with salt and pepper. Serve hot.\n\n"
            "JP:\n"
            "1. 鶏肉を洗い、米を軽く浸す。\n"
            "2. 米・にんにく・なつめ・高麗人参を鶏に詰める（または鍋に入れる）。\n"
            "3. 水を加えて弱火で煮込み、鶏肉がほろほろになるまで火を通す。\n"
            "4. 塩こしょうで味付けして完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Korean ginseng chicken soup (Samgyetang) (1 serving)"
            recipe.instructions = instructions_text          # ✅ update時も必ず上書き
            recipe.servings = 1
            recipe.cook_time_minutes = 75
            recipe.taste_profile = "Light"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean ginseng chicken soup (Samgyetang) (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=75,
                taste_profile="Light",
                cuisine_type="Korean",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients then add new ones
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcalはここでは入れない（後で calc_calories.py で計算）
        items = [
            ("whole chicken (small)", 400, "g"),
            ("glutinous rice", 30, "g"),
            ("garlic", 2, "clove"),
            ("ginger", 5, "g"),
            ("jujube (dried)", 2, "pc"),
            ("ginseng", 5, "g"),
            ("salt", 0.5, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("water", 700, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (17) Korean Dak Gomtang Gukbap For the Cold Winter (1 serving)
    # =========================
    def create_korean_dak_gomtang_gukbap_if_not_exists():
        title = "(17) Korean Dak Gomtang Gukbap For the Cold Winter / 鶏コムタンのクッパ（冬向け）"

        instructions_text = (
            "EN:\n"
            "1. Rinse chicken and simmer in water with garlic, ginger, and onion.\n"
            "2. Skim foam and simmer until rich broth forms.\n"
            "3. Remove chicken, shred meat, and strain broth.\n"
            "4. Season broth with salt and pepper.\n"
            "5. Put rice in a bowl, add shredded chicken, pour hot broth.\n"
            "6. Top with green onion (optional) and serve.\n\n"
            "JP:\n"
            "1. 鶏肉を洗い、にんにく・生姜・玉ねぎと一緒に水で煮る。\n"
            "2. アクを取り、弱火でじっくり煮て白濁スープにする。\n"
            "3. 鶏肉を取り出してほぐし、スープをこす。\n"
            "4. 塩こしょうで味付けする。\n"
            "5. ご飯にほぐし鶏をのせ、熱いスープを注ぐ。\n"
            "6. ねぎをのせて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Korean chicken bone broth rice soup (Dak Gomtang Gukbap) (1 serving)"
            recipe.instructions = instructions_text          # ✅ update時も必ず上書き
            recipe.servings = 1
            recipe.cook_time_minutes = 90
            recipe.taste_profile = "Light"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean chicken bone broth rice soup (Dak Gomtang Gukbap) (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=90,
                taste_profile="Light",
                cuisine_type="Korean",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcalはここでは入れない（後で calc_calories.py で計算）
        items = [
            ("chicken (with bone)", 400, "g"),
            ("garlic", 3, "clove"),
            ("ginger", 8, "g"),
            ("onion", 80, "g"),
            ("salt", 0.5, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("white rice", 180, "g"),      # cooked rice
            ("spring onion greens", 1, "tbsp"),
            ("water", 900, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-1) Burmese Coconut Turmeric Chicken (1 serving)
    # =========================
    def create_burmese_coconut_turmeric_chicken_if_not_exists():
        title = "Burmese Coconut Turmeric Chicken / ココナッツターメリック鶏（ビルマ風）"

        instructions_text = (
            "EN:\n"
            "1. Marinate chicken with turmeric, ginger, coriander, and oil (30 min–overnight).\n"
            "2. Sauté sweet potato cubes until lightly golden.\n"
            "3. Brown chicken, then add minced aromatics (garlic/ginger/shallot).\n"
            "4. Add stock/water and simmer about 30 min until tender.\n"
            "5. Stir in coconut milk, season with fish sauce and lime.\n"
            "6. Serve with crispy shallots and cilantro.\n\n"
            "JP:\n"
            "1. 鶏肉をターメリック・生姜・コリアンダー・油で下味（30分〜一晩）。\n"
            "2. さつまいもを軽く炒めて焼き色をつける。\n"
            "3. 鶏肉を焼き付け、にんにく/生姜/エシャロット等の香味を炒める。\n"
            "4. 水またはチキンスープを加え、約30分煮込む。\n"
            "5. ココナッツミルクを入れ、ナンプラーとライムで味を整える。\n"
            "6. フライドシャロットと香菜をのせて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style coconut turmeric chicken soup/curry (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 45
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style coconut turmeric chicken soup/curry (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Savory",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcal はここでは入れない（後で calc_calories.py で計算）
        items = [
            ("chicken thigh", 220, "g"),
            ("sweet potato", 120, "g"),
            ("coconut milk", 150, "ml"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),
            ("coriander (ground)", 1, "tsp"),
            ("turmeric", 1, "tsp"),
            ("oil", 1, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("lime juice", 1, "tbsp"),
            ("cilantro", 5, "g"),
            ("shallot (crispy)", 1, "tbsp"),
            ("water", 300, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-2) Burmese Chicken Curry - See-Pyan (1 serving)
    # =========================
    def create_burmese_chicken_curry_seepyan_if_not_exists():
        title = "Burmese Chicken Curry (See-Pyan) / ビルマ風チキンカレー（シーピャン）"

        instructions_text = (
            "EN:\n"
            "1. Make a curry base by sautéing onion until soft and lightly golden.\n"
            "2. Add garlic, ginger and curry spices; cook until fragrant.\n"
            "3. Add chicken pieces and stir to coat with the base.\n"
            "4. Add water/stock and simmer until chicken is tender.\n"
            "5. Add a little oil for Burmese-style 'see-pyan' finish (rich glossy layer).\n"
            "6. Season with salt/fish sauce and serve with rice.\n\n"
            "JP:\n"
            "1. 玉ねぎを炒めて甘みを出し、薄く色づくまで火を入れる。\n"
            "2. にんにく・生姜・カレー粉（スパイス）を加えて香りを出す。\n"
            "3. 鶏肉を入れて全体に絡める。\n"
            "4. 水（またはだし）を加え、鶏肉が柔らかくなるまで煮込む。\n"
            "5. 仕上げに少量の油を足し、ビルマ風の“シーピャン”（艶のある油の層）を作る。\n"
            "6. 塩/ナンプラーで味を整え、ご飯と一緒に。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style chicken curry (See-Pyan finish) (1 serving)"
            recipe.instructions = instructions_text           # ✅ update時も必ず上書き
            recipe.servings = 1
            recipe.cook_time_minutes = 45
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style chicken curry (See-Pyan finish) (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Savory",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe: remove old ingredients then add new ones
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcal はここでは入れない（後で calc_calories.py で計算）
        items = [
            ("chicken thigh", 220, "g"),
            ("onion", 120, "g"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),
            ("turmeric", 0.5, "tsp"),
            ("cumin", 0.5, "tsp"),
            ("coriander (ground)", 0.5, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("salt", 0.5, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("oil", 2, "tsp"),          # includes “see-pyan” finish
            ("water", 250, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-3) Fragrant Chicken and Potato Curry (1 serving)
    # =========================
    def create_burmese_fragrant_chicken_potato_curry_if_not_exists():
        title = "B-3 Fragrant Chicken and Potato Curry / 香り高い鶏とじゃがいものカレー（ビルマ風）"

        instructions_text = (
            "EN:\n"
            "1. Marinate chicken with ginger, garlic, turmeric, paprika, and salt (30 min–overnight).\n"
            "2. Slice onions and sauté in oil until fragrant and lightly caramelized.\n"
            "3. Add chicken and sear for about 8–10 minutes.\n"
            "4. Add cinnamon stick, bay leaf, and water/stock. Simmer ~15 minutes.\n"
            "5. Add potatoes and cook until tender.\n"
            "6. Finish with ground cumin and coriander, rest a few minutes, serve with rice.\n\n"
            "JP:\n"
            "1. 鶏肉を生姜・にんにく・ターメリック・パプリカ・塩で下味（30分〜一晩）。\n"
            "2. 玉ねぎを油で炒め、香りと甘みを出す。\n"
            "3. 鶏肉を加えて8〜10分ほど焼き付ける。\n"
            "4. シナモン・ローリエ・水（またはだし）を入れて15分ほど煮る。\n"
            "5. じゃがいもを入れて柔らかくなるまで煮る。\n"
            "6. 仕上げにクミンとコリアンダーを加え、少し休ませてご飯と一緒に。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style fragrant chicken and potato curry (1 serving)"
            recipe.instructions = instructions_text   # ✅ update時も必ず上書き
            recipe.servings = 1
            recipe.cook_time_minutes = 60
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style fragrant chicken and potato curry (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=60,
                taste_profile="Savory",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcal はここでは入れない（後で calc_calories.py で計算）
        items = [
            ("chicken thigh", 220, "g"),
            ("potato", 150, "g"),
            ("onion", 120, "g"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),
            ("turmeric", 0.5, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("salt", 0.5, "tsp"),
            ("cumin", 0.5, "tsp"),
            ("coriander (ground)", 0.5, "tsp"),
            ("cinnamon stick", 0.5, "pc"),
            ("bay leaf", 1, "pc"),
            ("oil", 2, "tsp"),
            ("water", 300, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-4) Fragrant Chicken and Bottle Gourd Curry (1 serving)
    # =========================
    def create_burmese_fragrant_chicken_bottle_gourd_curry_if_not_exists():
        title = "B-4 Fragrant Chicken and Bottle Gourd Curry / 鶏と夕顔（ひょうたん瓜）の香りカレー（ビルマ風）"

        instructions_text = (
            "EN:\n"
            "1. Marinate chicken with salt, paprika, and turmeric for 30 minutes.\n"
            "2. In oil, sauté onions with garlic, ginger, and lemongrass until soft and lightly browned.\n"
            "3. Add marinated chicken, cover, and cook on low heat about 20 minutes (steam in its juices).\n"
            "4. Add bottle gourd, a little sugar, more paprika/turmeric, and fish sauce.\n"
            "5. Cover and cook about 20 minutes until gourd is tender and gravy forms.\n"
            "6. Taste and adjust seasoning. Serve with rice.\n\n"
            "JP:\n"
            "1. 鶏肉を塩・パプリカ・ターメリックで30分下味。\n"
            "2. 油で玉ねぎ・にんにく・生姜・レモングラスを炒め、柔らかく薄く色づくまで。\n"
            "3. 鶏肉を加え、蓋をして弱火で約20分（蒸し煮）。\n"
            "4. 夕顔（ひょうたん瓜）と砂糖少量、追加のパプリカ/ターメリック、ナンプラーを入れる。\n"
            "5. さらに蓋をして約20分、瓜が柔らかくなるまで煮る（瓜の水分でグレイビーができる）。\n"
            "6. 味を整えてご飯と一緒に。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style fragrant chicken and bottle gourd curry (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 45
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style fragrant chicken and bottle gourd curry (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Savory",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcal はここでは入れない（後で calc_calories.py で計算）
        items = [
            ("chicken thigh", 220, "g"),
            ("bottle gourd", 200, "g"),
            ("onion", 120, "g"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),
            ("lemongrass", 1, "stalk"),
            ("paprika", 0.75, "tsp"),
            ("turmeric", 0.75, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("salt", 0.5, "tsp"),
            ("oil", 2, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-5) Spiced Chicken and Yellow Split Pea Curry (1 serving)
    # =========================
    def create_burmese_chicken_yellow_split_pea_curry_if_not_exists():
        title = "B-5 Spiced Chicken and Yellow Split Pea Curry / 鶏とイエロースプリットピーのスパイスカレー（ビルマ風）"

        instructions_text = (
            "EN:\n"
            "1. Soak yellow split peas overnight (or pre-cook 20 minutes if short on time).\n"
            "2. Season chicken with paprika, turmeric, and salt.\n"
            "3. Brown a whole piece of ginger in oil, then sauté onions, garlic, chiles, and bay leaf.\n"
            "4. Remove onion base, then brown chicken.\n"
            "5. Return onion base, add water, simmer ~25 minutes until chicken is almost tender.\n"
            "6. Add soaked split peas + Madras curry + garam masala. Simmer 45–55 minutes until peas are tender and sauce thick.\n"
            "7. Discard ginger and bay leaf. Serve with rice; garnish cilantro + lime.\n\n"
            "JP:\n"
            "1. イエロースプリットピーを一晩浸水（時間がなければ20分下茹で）。\n"
            "2. 鶏肉にパプリカ・ターメリック・塩で下味。\n"
            "3. 油で生姜の塊を炒めて香りを出し、玉ねぎ・にんにく・唐辛子・ローリエを炒める。\n"
            "4. 炒め玉ねぎベースを一旦取り出し、鶏肉を焼き付ける。\n"
            "5. 玉ねぎベースを戻し、水を入れて約25分、鶏がほぼ柔らかくなるまで煮る。\n"
            "6. 豆＋マドラスカレー粉＋ガラムマサラを入れ、45〜55分煮込み濃度を出す。\n"
            "7. 生姜とローリエを取り除き、ご飯と一緒に。香菜とライムを添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style spiced chicken curry with yellow split peas (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 110  # (25 + 55) + prep buffer
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style spiced chicken curry with yellow split peas (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=110,
                taste_profile="Savory",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcal はここでは入れない（後で calc_calories.py で計算）
        # NOTE: quantities are practical estimates because the doc section is summary-only.
        items = [
            ("chicken thigh (bone-in)", 320, "g"),
            ("yellow split peas", 70, "g"),          # dry
            ("onion", 150, "g"),
            ("garlic", 3, "clove"),
            ("ginger", 20, "g"),                    # whole piece (for browning + flavor)
            ("chili", 1, "pc"),
            ("bay leaf", 1, "pc"),
            ("paprika", 0.5, "tsp"),
            ("turmeric", 0.5, "tsp"),
            ("salt", 0.5, "tsp"),
            ("madras curry powder", 1.0, "tsp"),
            ("garam masala", 0.5, "tsp"),
            ("oil", 2.0, "tsp"),
            ("water", 450, "ml"),
            ("cilantro", 5, "g"),
            ("lime", 0.5, "pc"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-6) Burmese Chicken Tendons & Gizzards Curry (1 serving)
    # =========================
    def create_burmese_chicken_tendon_gizzard_curry_if_not_exists():
        title = "B-6 Chicken Tendons & Gizzards Curry / 鶏すじ・砂肝のビルマ風カレー"

        instructions_text = (
            "EN:\n"
            "1. Clean gizzards and tendons well.\n"
            "2. Sauté chopped onion, garlic, and ginger in oil until fragrant.\n"
            "3. Add Burmese curry powder + turmeric (and paprika/chili if you like) to bloom spices in the oil.\n"
            "4. Add tendons and gizzards; coat with the spice base.\n"
            "5. Add a small amount of water, cover, and braise on low heat for 1–2 hours until very tender.\n"
            "   (Pressure cooker: 20–30 minutes on high pressure.)\n"
            "6. Season with fish sauce and salt. Sauce should be thick and cling to the meat. Serve with rice.\n\n"
            "JP:\n"
            "1. 砂肝と鶏すじをよく洗い、下処理する。\n"
            "2. 玉ねぎ・にんにく・生姜を油で炒めて香りを出す。\n"
            "3. ビルマ風カレー粉＋ターメリック（好みでパプリカ/チリ）を入れて油で香りを立てる。\n"
            "4. 砂肝と鶏すじを加え、スパイスに絡める。\n"
            "5. 少量の水を加えて蓋をし、弱火で1〜2時間やわらかくなるまで煮込む。\n"
            "   （圧力鍋なら高圧20〜30分。）\n"
            "6. ナンプラーと塩で味を整える。とろみがあり肉に絡む濃さになったら完成。ご飯と一緒に。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style curry with chicken tendons and gizzards (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 120
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style curry with chicken tendons and gizzards (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=120,
                taste_profile="Savory",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # kcal は後で calc_calories.py で計算
        items = [
            ("chicken gizzard", 200, "g"),
            ("chicken tendon", 150, "g"),
            ("onion", 150, "g"),
            ("garlic", 3, "clove"),
            ("ginger", 15, "g"),
            ("Burmese curry powder", 1.5, "tsp"),
            ("turmeric", 0.5, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("chili powder", 0.5, "tsp"),
            ("fish sauce", 1.0, "tsp"),
            ("salt", 0.5, "tsp"),
            ("oil", 2.0, "tsp"),
            ("water", 250, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-7) Spicy Roasted Chicken & Cabbage Salad (1 serving)
    # =========================
    def create_burmese_spicy_roasted_chicken_cabbage_salad_if_not_exists():
        title = "B-7 Spicy Roasted Chicken & Cabbage Salad / スパイシーローストチキンとキャベツのサラダ（ビルマ風）"

        instructions_text = (
            "EN:\n"
            "1. Coat chicken with turmeric, paprika, chili powder, pepper, and salt.\n"
            "2. Roast at 200°C for ~35 minutes until cooked through.\n"
            "3. Cool slightly and shred the chicken.\n"
            "4. Slice cabbage and onion/shallot thinly.\n"
            "5. Mix dressing: lime juice + fish sauce + a little sugar + chili flakes.\n"
            "6. Toss chicken and vegetables with dressing.\n"
            "7. Finish with toasted gram flour (optional) and cilantro. Serve immediately.\n\n"
            "JP:\n"
            "1. 鶏肉にターメリック・パプリカ・唐辛子・胡椒・塩をまぶす。\n"
            "2. 200℃で約35分ローストし、中まで火を通す。\n"
            "3. 少し冷まして鶏肉をほぐす。\n"
            "4. キャベツと玉ねぎ（またはシャロット）を薄切り。\n"
            "5. ドレッシング：ライム果汁＋ナンプラー＋砂糖少量＋チリ。\n"
            "6. 鶏肉と野菜を和える。\n"
            "7. 仕上げに炒ったひよこ豆粉（任意）と香菜をのせ、すぐ食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style spicy roasted chicken cabbage salad (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 45
            recipe.taste_profile = "Spicy-Tangy"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style spicy roasted chicken cabbage salad (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Spicy-Tangy",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # kcal は後で calc_calories.py で計算
        items = [
            ("chicken thigh", 220, "g"),
            ("cabbage", 180, "g"),
            ("onion", 60, "g"),
            ("turmeric", 0.5, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("chili powder", 0.5, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("salt", 0.5, "tsp"),
            ("lime juice", 1.5, "tbsp"),
            ("fish sauce", 1.5, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("chili flakes", 0.5, "tsp"),
            ("gram flour (toasted)", 1, "tsp"),   # optional
            ("cilantro", 5, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (B-8) Spiced Chicken Curry (1 serving)
    # =========================
    def create_burmese_spiced_chicken_curry_if_not_exists():
        title = "B-8 Spiced Chicken Curry / スパイスチキンカレー（ビルマ風）"

        instructions_text = (
            "EN:\n"
            "1. Marinate chicken with garam masala, curry powder, fenugreek, coriander, cumin, and turmeric for ~1 hour.\n"
            "2. Blend onion + ginger + garlic + cayenne + paprika into a smooth paste.\n"
            "3. Fry the paste in oil for 6–7 minutes.\n"
            "4. Add chicken and sear.\n"
            "5. Add chopped tomatoes, lemongrass paste, fish sauce, and water.\n"
            "6. Simmer ~25 minutes until chicken is cooked and sauce thickens.\n"
            "7. Serve with rice.\n\n"
            "JP:\n"
            "1. 鶏肉をガラムマサラ・カレー粉・フェヌグリーク・コリアンダー・クミン・ターメリックで約1時間下味。\n"
            "2. 玉ねぎ＋生姜＋にんにく＋カイエン＋パプリカをペースト状にする。\n"
            "3. 油でペーストを6〜7分炒める。\n"
            "4. 鶏肉を加えて焼き付ける。\n"
            "5. トマト、レモングラスペースト、ナンプラー、水を入れる。\n"
            "6. 約25分煮て、とろみが出たら完成。\n"
            "7. ご飯と一緒に。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Burmese-style spiced chicken curry (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 40   # (paste fry 6-7) + (simmer ~25) + buffer
            recipe.taste_profile = "Savory-Spicy"
            recipe.cuisine_type = "Burmese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Burmese-style spiced chicken curry (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=40,
                taste_profile="Savory-Spicy",
                cuisine_type="Burmese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※ kcal は後で calc_calories.py で計算
        # NOTE: The doc section is summary-only, so amounts are practical estimates.
        items = [
            ("chicken thigh", 220, "g"),
            ("onion", 150, "g"),
            ("ginger", 15, "g"),
            ("garlic", 3, "clove"),
            ("oil", 2.0, "tsp"),

            ("garam masala", 0.5, "tsp"),
            ("curry powder", 1.0, "tsp"),
            ("fenugreek", 0.25, "tsp"),
            ("coriander powder", 0.5, "tsp"),
            ("cumin", 0.5, "tsp"),
            ("turmeric", 0.5, "tsp"),
            ("cayenne pepper", 0.25, "tsp"),
            ("paprika", 1.0, "tsp"),

            ("tomato", 200, "g"),
            ("lemongrass paste", 1.0, "tsp"),
            ("fish sauce", 2.0, "tsp"),
            ("water", 250, "ml"),
            ("salt", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (kcal will be calculated later)")

    # =========================
    # (T-1) Sweet & Spicy Thai Chicken (1 serving)
    # =========================
    def create_t1_sweet_spicy_thai_chicken_if_not_exists():
        title = "Sweet & Spicy Thai Chicken / タイ風甘辛チキン"

        instructions_text = (
            "EN:\n"
            "1. Toss chicken with soy sauce + cornstarch; rest 15–20 min.\n"
            "2. Whisk sauce: honey, soy sauce, rice vinegar (or lime), sriracha, fish sauce, garlic, ginger.\n"
            "3. Stir-fry chicken in oil 5–7 min until cooked.\n"
            "4. Pour sauce, simmer 2–3 min until sticky glaze.\n"
            "5. Garnish green onion + sesame + cilantro; serve with jasmine rice.\n\n"
            "JP:\n"
            "1. 鶏肉に醤油＋片栗粉を絡め15〜20分置く。\n"
            "2. はちみつ・醤油・酢(orライム)・シラチャ・ナンプラー・にんにく・生姜でタレ作り。\n"
            "3. 油で鶏肉を5〜7分炒めて火を通す。\n"
            "4. タレを入れ2〜3分煮詰め、照りを出す。\n"
            "5. ねぎ・ごま・香菜をのせ、ジャスミンライスと。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Sweet, spicy, salty, sour Thai-style glazed chicken (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 20
            recipe.taste_profile = "Sweet-Spicy"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Sweet, spicy, salty, sour Thai-style glazed chicken (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Sweet-Spicy",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken thigh", 225, "g"),
            ("soy sauce", 1, "tbsp"),
            ("cornstarch", 1, "tbsp"),
            ("honey", 1, "tbsp"),
            ("soy sauce", 1, "tbsp"),
            ("rice vinegar", 2, "tsp"),   # or lime juice
            ("sriracha", 2, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("garlic", 2, "clove"),
            ("ginger", 1, "tsp"),
            ("oil", 1, "tbsp"),
            ("spring onion greens", 1, "tbsp"),
            ("sesame seeds", 1, "tsp"),
            ("cilantro", 5, "g"),
        ]
        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-2) Thai Basil Chicken (1 serving)
    # =========================
    def create_t2_thai_basil_chicken_if_not_exists():
        title = "Thai Basil Chicken / ガパオ風バジル鶏"

        instructions_text = (
            "EN:\n"
            "1. Mix sauce: oyster sauce, light soy, dark soy, fish sauce, sugar.\n"
            "2. Stir-fry garlic + chilies (and shallot) 30–60 sec.\n"
            "3. Add ground chicken; stir-fry 2–3 min.\n"
            "4. Add sauce; cook 1 min.\n"
            "5. Turn off heat; toss basil until wilted.\n"
            "6. Serve with jasmine rice (fried egg optional).\n\n"
            "JP:\n"
            "1. オイスター・薄口醤油・濃口(色用)・ナンプラー・砂糖を混ぜる。\n"
            "2. にんにく＋唐辛子(＋シャロット)を30〜60秒炒める。\n"
            "3. 鶏ひき肉を入れ2〜3分炒める。\n"
            "4. タレを入れ1分。\n"
            "5. 火を止めバジルを加えてしんなりさせる。\n"
            "6. ジャスミンライスにのせる（目玉焼きは任意）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Thai basil stir-fry (Gai Pad Krapow style) (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 15
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Thai basil stir-fry (Gai Pad Krapow style) (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=15,
                taste_profile="Spicy-Savory",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("ground chicken", 225, "g"),
            ("garlic", 4, "clove"),
            ("thai chili", 3, "pc"),
            ("shallot", 30, "g"),
            ("oyster sauce", 2, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("dark soy sauce", 1, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),
            ("thai basil", 20, "g"),
            ("oil", 2, "tsp"),
            ("white rice", 180, "g"),
            ("egg", 1, "pc"),
        ]
        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-3) Thai Green Chicken Curry (1 serving)
    # =========================
    def create_t3_thai_green_chicken_curry_if_not_exists():
        title = "Thai Green Chicken Curry / グリーンカレー（鶏）"

        instructions_text = (
            "EN:\n"
            "1. Fry green curry paste in thick coconut cream 2–3 min.\n"
            "2. Add chicken; stir to coat and seal.\n"
            "3. Add remaining coconut milk + vegetables; simmer 10–15 min.\n"
            "4. Season with fish sauce + sugar; add kaffir lime leaves.\n"
            "5. Turn off heat; stir in Thai basil + lime juice.\n"
            "6. Serve with jasmine rice.\n\n"
            "JP:\n"
            "1. ココナッツクリームでグリーンカレーペーストを2〜3分炒める。\n"
            "2. 鶏肉を入れて絡め、表面を焼く。\n"
            "3. ココナッツミルク＋野菜を入れ10〜15分煮る。\n"
            "4. ナンプラー＋砂糖で調整、こぶみかんの葉を入れる。\n"
            "5. 火を止めバジル＋ライムで仕上げ。\n"
            "6. ジャスミンライスと。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Creamy Thai green curry with chicken (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 25
            recipe.taste_profile = "Spicy-Coconut"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Creamy Thai green curry with chicken (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=25,
                taste_profile="Spicy-Coconut",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken thigh", 225, "g"),
            ("green curry paste", 2, "tbsp"),
            ("coconut milk", 250, "ml"),
            ("chicken stock", 50, "ml"),
            ("thai eggplant", 100, "g"),
            ("bell pepper", 80, "g"),
            ("bamboo shoots", 80, "g"),
            ("kaffir lime leaf", 2, "pc"),
            ("fish sauce", 2, "tsp"),
            ("palm sugar", 1, "tsp"),
            ("thai basil", 15, "g"),
            ("lime juice", 1, "tsp"),
            ("white rice", 180, "g"),
        ]
        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-4) Chili Garlic Chicken (1 serving)
    # =========================
    def create_t4_chili_garlic_chicken_if_not_exists():
        title = "Chili Garlic Chicken / チリガーリックチキン"

        instructions_text = (
            "EN:\n"
            "1. Marinate chicken with soy sauce + cornstarch 15–20 min.\n"
            "2. Mix sauce: garlic, chilies, soy, honey, vinegar/lime, sesame oil, broth.\n"
            "3. Stir-fry chicken 5–7 min; remove.\n"
            "4. Sauté ginger (optional) 30 sec.\n"
            "5. Return chicken; add sauce; cook 2–3 min until thick.\n"
            "6. Serve with rice/noodles; garnish green onion + sesame.\n\n"
            "JP:\n"
            "1. 鶏肉を醤油＋片栗粉で15〜20分下味。\n"
            "2. にんにく・唐辛子・醤油・はちみつ・酢(orライム)・ごま油・だしでタレ。\n"
            "3. 鶏肉を5〜7分炒め、一旦取り出す。\n"
            "4. 生姜(任意)を30秒炒める。\n"
            "5. 鶏肉を戻しタレを入れ2〜3分煮詰める。\n"
            "6. ご飯/麺と。ねぎ・ごまを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            recipe.description = "Sticky spicy garlic chicken stir-fry (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 20
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Sticky spicy garlic chicken stir-fry (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Spicy-Savory",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken thigh", 225, "g"),
            ("soy sauce", 1, "tbsp"),
            ("cornstarch", 1, "tsp"),
            ("garlic", 6, "clove"),
            ("thai chili", 2, "pc"),
            ("soy sauce", 1, "tbsp"),
            ("honey", 2, "tsp"),
            ("rice vinegar", 1, "tbsp"),
            ("sesame oil", 1, "tsp"),
            ("chicken stock", 60, "ml"),
            ("oil", 2, "tsp"),
            ("ginger", 1, "tsp"),
            ("spring onion greens", 1, "tbsp"),
            ("sesame seeds", 1, "tsp"),
        ]
        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-5) Phat Kaphrao (Thai Holy Basil Stir-Fry) (1 serving)
    # =========================
    def create_t5_phat_kaphrao_if_not_exists():
        title = "Phat Kaphrao (Thai Holy Basil Stir-Fry) / ガパオ炒め（ホーリーバジル）"

        instructions_text = (
            "EN:\n"
            "1. Mix sauce: oyster sauce, soy sauce, dark soy sauce, fish sauce, sugar.\n"
            "2. Heat oil in a hot wok. Stir-fry garlic + chilies (+ shallot) 30–60 sec.\n"
            "3. Add ground chicken and stir-fry 2–3 min until mostly cooked.\n"
            "4. Pour sauce and cook 1 min to coat.\n"
            "5. Turn off heat; toss holy basil until just wilted.\n"
            "6. Serve over jasmine rice (fried egg optional).\n\n"
            "JP:\n"
            "1. タレ：オイスターソース・醤油・濃口醤油(色用)・ナンプラー・砂糖を混ぜる。\n"
            "2. 強火で油→にんにく＋唐辛子（＋シャロット）を30〜60秒炒める。\n"
            "3. 鶏ひき肉を入れ2〜3分炒め、ほぼ火を通す。\n"
            "4. タレを入れて1分、全体に絡める。\n"
            "5. 火を止め、ホーリーバジルをさっと混ぜてしんなりさせる。\n"
            "6. ジャスミンライスにのせる（目玉焼きは任意）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        #  အရေးကြီး: ရှိပြီးသား recipe ဖြစ်လည်း instructions ကို အမြဲ update (NULL မဖြစ်အောင်)
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Classic Thai street-food basil stir-fry (1 serving)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 15
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Classic Thai street-food basil stir-fry (1 serving)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=15,
                taste_profile="Spicy-Savory",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # update safe (ingredients reset)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Doc ကို 1 serving အဖြစ် scale down (original: 450g) :contentReference[oaicite:1]{index=1}
        items = [
            ("ground chicken", 225, "g"),
            ("garlic", 4, "clove"),
            ("thai chili", 3, "pc"),
            ("shallot", 30, "g"),              # optional
            ("holy basil", 20, "g"),

            ("oyster sauce", 2, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("dark soy sauce", 1, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),

            ("oil", 2, "tsp"),
            ("white rice", 180, "g"),
            ("egg", 1, "pc"),                  # optional fried egg
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-6) Kung Pao Chicken (1 serving)
    # =========================
    def create_kung_pao_chicken_if_not_exists():
        title = "Kung Pao Chicken (宫保鸡丁) / クンパオチキン"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Marinate chicken with soy sauce, cornstarch, and Shaoxing wine (15–20 min).\n"
            "2. Mix sauce ingredients in a bowl.\n"
            "3. Stir-fry dried chilies + Sichuan peppercorns in oil (30–60 sec).\n"
            "4. Add chicken and stir-fry (3–4 min).\n"
            "5. Add garlic, ginger, green onions. Add sauce and thicken (1–2 min).\n"
            "6. Turn off heat, add peanuts + sesame oil. Serve with rice.\n\n"
            "JP:\n"
            "1. 鶏肉にしょうゆ・片栗粉・紹興酒を揉み込み、15〜20分漬ける。\n"
            "2. ソース材料を混ぜておく。\n"
            "3. 油で唐辛子と花椒を30〜60秒炒めて香りを出す。\n"
            "4. 鶏肉を入れて3〜4分炒める。\n"
            "5. にんにく・生姜・長ねぎを加え、ソースを入れて1〜2分とろみを付ける。\n"
            "6. 火を止め、ピーナッツとごま油を加える。ご飯と一緒に。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        #  exists ဖြစ်နေရင်လည်း instructions ကို update လုပ်ရမယ် (NULL မဖြစ်အောင်)
            recipe.description = "Classic Sichuan stir-fry (1 serving) / 四川風炒め (一人前)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 20
            recipe.taste_profile = "Spicy-Sweet"
            recipe.cuisine_type = "Chinese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Classic Sichuan stir-fry (1 serving) / 四川風炒め (一人前)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Spicy-Sweet",
                cuisine_type="Chinese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients replace (safe update)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Based on 450g recipe scaled to ~225g (1 serving). :contentReference[oaicite:1]{index=1}
        items = [
            # Chicken & Marinade
            ("chicken breast", 225, "g"),
            ("soy sauce", 0.5, "tbsp"),
            ("cornstarch", 0.5, "tsp"),
            ("shaoxing wine", 0.5, "tsp"),

            # Sauce
            ("soy sauce", 1.5, "tbsp"),
            ("chinkiang vinegar", 1.0, "tbsp"),
            ("shaoxing wine", 0.5, "tbsp"),
            ("cornstarch", 0.5, "tsp"),
            ("sugar", 0.5, "tbsp"),
            ("chicken broth", 0.125, "cup"),

         # Stir-Fry
            ("oil", 1.0, "tbsp"),
            ("dried red chilies", 4, "piece"),
            ("sichuan peppercorns", 0.5, "tsp"),
            ("garlic", 2, "clove"),
            ("ginger", 0.5, "inch"),
            ("green onions", 2, "piece"),
            ("peanuts", 0.25, "cup"),
            ("sesame oil", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (1 serving)")

    # =========================
    # (T-7) Thai Green Chicken Curry (Gaeng Keow Wan Gai) (1 serving)
    # =========================
    def create_t7_thai_green_chicken_curry_if_not_exists():
        title = "Thai Green Chicken Curry / タイ・グリーンカレー（鶏）"

        instructions_text = (
            "EN:\n"
            "1. Heat thick coconut cream from the can in a pot. Fry green curry paste 2–3 min until fragrant.\n"
            "2. Add sliced chicken and stir-fry until coated and sealed.\n"
            "3. Add remaining coconut milk + eggplant + bamboo shoots. Simmer 10–15 min until cooked.\n"
            "4. Season with kaffir lime leaves, fish sauce, and palm/brown sugar. Balance taste.\n"
            "5. Turn off heat; stir in Thai basil and a squeeze of lime juice.\n"
            "6. Serve with jasmine rice.\n\n"
            "JP:\n"
            "1. 鍋でココナッツミルク上部の濃い部分（クリーム）を温め、グリーンカレーペーストを2〜3分炒めて香りを出す。\n"
            "2. 鶏肉を入れてペーストを絡め、表面をさっと焼く。\n"
            "3. 残りのココナッツミルク＋ナス＋タケノコを入れて弱めの沸騰で10〜15分煮る。\n"
            "4. こぶみかんの葉・ナンプラー・砂糖で味を整える。\n"
            "5. 火を止めてタイバジルとライム果汁を加える。\n"
            "6. ジャスミンライスと一緒に。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        #  exists ဖြစ်လည်း instructions ကို အမြဲ update (NULL မဖြစ်အောင်)
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Aromatic Thai green curry (1 serving) / 香り高いグリーンカレー（一人前）"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 30
            recipe.taste_profile = "Spicy-Creamy"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Aromatic Thai green curry (1 serving) / 香り高いグリーンカレー（一人前）",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=30,
                taste_profile="Spicy-Creamy",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients reset (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Doc key ingredients: green curry paste, chicken, vegetables, coconut milk, kaffir leaves, sugar, fish sauce, lime, thai basil :contentReference[oaicite:1]{index=1}
        # 1 lb(500g) chicken + 400ml coconut milk => 1 serving အဖြစ် approx 1/2 scale
        items = [
            ("chicken thigh", 250, "g"),          # or chicken breast
            ("green curry paste", 1.25, "tbsp"),
            ("coconut milk", 200, "ml"),

            ("thai eggplant", 80, "g"),
            ("bamboo shoots", 60, "g"),
            ("bell pepper", 80, "g"),
            ("thai basil", 10, "g"),

            ("kaffir lime leaves", 2, "pc"),
            ("fish sauce", 1.5, "tbsp"),
            ("brown sugar", 0.75, "tbsp"),
            ("lime juice", 1, "tbsp"),

            ("white rice", 180, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-8) Thai Fried Chicken (Gai Tod) (1 serving)
    # =========================
    def create_t8_thai_fried_chicken_if_not_exists():
        title = "Thai Fried Chicken (Gai Tod) / タイ風フライドチキン"

        instructions_text = (
            "EN:\n"
            "1. Pound cilantro stems (or root), garlic, and white pepper into a paste.\n"
            "2. Mix paste with fish sauce and sugar; coat chicken and marinate 2+ hours (best overnight).\n"
            "3. Dredge chicken in rice flour (or rice flour + all-purpose flour), shake off excess.\n"
            "4. Fry at 160–175°C (325–350°F) until golden and cooked through (8–12 min).\n"
            "5. Optional: double-fry briefly for extra crisp.\n"
            "6. Serve hot with sweet chili sauce.\n\n"
            "JP:\n"
            "1. パクチーの茎（または根）、にんにく、白こしょうを潰してペーストにする。\n"
            "2. ナンプラーと砂糖を混ぜ、鶏肉に絡めて2時間以上（できれば一晩）漬ける。\n"
            "3. 米粉（または米粉＋薄力粉）を薄くまぶす。\n"
            "4. 160〜175℃で8〜12分、こんがり揚げて中まで火を通す。\n"
            "5. さらにカリッとさせたい場合は二度揚げ。\n"
            "6. スイートチリソースなどで食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        #  exists ဖြစ်လည်း instructions ကို update (NULL မဖြစ်အောင်)
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Crispy Thai-style fried chicken (1 serving) / クリスピーなタイ風唐揚げ（一人前）"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 25   # frying + prep (marinate time is written in instructions)
            recipe.taste_profile = "Crispy-Savory"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy Thai-style fried chicken (1 serving) / クリスピーなタイ風唐揚げ（一人前）",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=25,
                taste_profile="Crispy-Savory",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients reset (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Notes:
        # - Frying oil "absorption" only (avoid huge oil calories)
        items = [
            ("chicken thigh", 250, "g"),
            ("garlic", 2, "clove"),
            ("cilantro", 10, "g"),          # cilantro stems/root substitute
            ("white pepper", 0.25, "tsp"),
            ("fish sauce", 1, "tbsp"),
            ("sugar", 0.5, "tsp"),
            ("rice flour", 50, "g"),
            ("oil", 1, "tbsp"),             # absorbed oil estimate
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-9) Chili Garlic Chicken (1 serving)
    # =========================
    def create_t9_chili_garlic_chicken_if_not_exists():
        title = "Chili Garlic Chicken / チリガーリックチキン"

        instructions_text = (
            "EN:\n"
            "1. Marinate chicken with soy sauce + cornstarch for 15–20 minutes.\n"
            "2. Mix sauce: garlic, chilies, soy sauce, honey, rice vinegar, sesame oil, chicken broth (and ginger optional).\n"
            "3. Stir-fry chicken in oil 5–7 min until cooked; remove.\n"
            "4. Sauté ginger 30 sec (optional).\n"
            "5. Return chicken, add sauce, cook 2–3 min until thick and sticky.\n"
            "6. Garnish with green onions + sesame seeds; serve with rice/noodles.\n\n"
            "JP:\n"
            "1. 鶏肉をしょうゆ＋片栗粉で15〜20分下味。\n"
            "2. タレ（にんにく・唐辛子・しょうゆ・はちみつ・米酢・ごま油・鶏だし、好みで生姜）を混ぜる。\n"
            "3. 油で鶏肉を5〜7分炒めて火を通し、一度取り出す。\n"
            "4. 同じ鍋で生姜を30秒炒める（任意）。\n"
            "5. 鶏肉を戻し、タレを入れて2〜3分煮からめてとろみを付ける。\n"
            "6. 青ねぎとごまを散らし、ご飯/麺で。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        #  exists ဖြစ်လည်း instructions ကို update (NULL မဖြစ်အောင်)
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Spicy, sticky stir-fry chicken (1 serving) / 辛旨スティッキーチキン（一人前）"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 25
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Spicy, sticky stir-fry chicken (1 serving) / 辛旨スティッキーチキン（一人前）",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=25,
                taste_profile="Spicy-Savory",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients reset (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Thai.docx base = 450g chicken => 1 serving အတွက် ~1/2 scale :contentReference[oaicite:1]{index=1}
        items = [
            ("chicken thigh", 225, "g"),
            ("soy sauce", 0.5, "tbsp"),
            ("cornstarch", 0.5, "tsp"),

            ("garlic", 4, "clove"),
            ("thai chili", 1, "tbsp"),          # or adjust
            ("soy sauce", 1.5, "tbsp"),
            ("honey", 1, "tbsp"),
            ("rice vinegar", 0.5, "tbsp"),
            ("sesame oil", 0.5, "tsp"),
            ("chicken broth", 30, "ml"),
            ("oil", 1, "tbsp"),
            ("ginger", 0.5, "tsp"),             # optional
            ("green onion", 1, "pc"),
            ("sesame seeds", 0.5, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (T-10) Phat Kaphrao / Thai Holy Basil Stir-Fry (1 serving)
    # =========================
    def create_t10_phat_kaphrao_if_not_exists():
        title = "Phat Kaphrao (Thai Holy Basil Stir-Fry) / ガパオ（鶏ひき肉のバジル炒め）"

        instructions_text = (
            "EN:\n"
            "1. Mix the sauce: oyster sauce, soy sauce, fish sauce, sugar (and dark soy sauce for color).\n"
            "2. Heat a wok very hot. Add oil, then garlic + chilies (and shallot if using) for 30–60 sec.\n"
            "3. Add ground chicken. Break up and stir-fry 2–3 min until mostly cooked.\n"
            "4. Pour in sauce, cook ~1 min until well-coated.\n"
            "5. Turn off heat; stir in holy basil until just wilted.\n"
            "6. Serve over jasmine rice, top with a fried egg if you like.\n\n"
            "JP:\n"
            "1. タレ（オイスターソース、しょうゆ、ナンプラー、砂糖＋色付けに濃口/たまり等）を混ぜる。\n"
            "2. 中華鍋を強火で熱し、油→にんにく＋唐辛子（あればエシャロット）を30〜60秒炒める。\n"
            "3. 鶏ひき肉を入れ、ほぐしながら2〜3分炒める。\n"
            "4. タレを入れて約1分、全体に絡める。\n"
            "5. 火を止め、ホーリーバジル（なければタイバジル）を加えてさっとしんなりさせる。\n"
            "6. ジャスミンライスにのせ、好みで目玉焼きを。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        #  exists ဖြစ်လည်း instructions ကို update (NULL မဖြစ်အောင်)
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Thai holy basil stir-fry (1 serving) / ガパオ（一人前）"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 15
            recipe.taste_profile = "Spicy-Savory"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Thai holy basil stir-fry (1 serving) / ガパオ（一人前）",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=15,
                taste_profile="Spicy-Savory",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients reset (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Doc base: 450g ground chicken, 2 tbsp oyster sauce, etc. -> 1 serving အတွက် ~1/2 scale
        items = [
            ("ground chicken", 225, "g"),
            ("garlic", 3, "clove"),
            ("thai chili", 2, "pc"),
            ("shallot", 0.5, "pc"),          # optional in doc but keep as small amount

            ("oyster sauce", 1, "tbsp"),
            ("soy sauce", 0.5, "tbsp"),
            ("dark soy sauce", 0.5, "tsp"),  # for color
            ("fish sauce", 0.5, "tsp"),
            ("sugar", 0.5, "tsp"),

            ("oil", 1, "tbsp"),
            ("thai basil", 20, "g"),         # holy basil substitute
            ("white rice", 180, "g"),
            ("egg", 1, "pc"),                # optional topping but kcal calc အတွက်ထည့်ထား
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # W-1 Simple Slow Cooker Chicken Breasts (1 serving)
    # =========================
    def create_w1_slow_cooker_chicken_breast_if_not_exists():
        title = "Simple Slow Cooker Chicken Breasts / スロークッカー鶏むね肉"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Pour chicken broth into the slow cooker.\n"
            "2. Mix salt, onion powder, dried thyme, paprika, black pepper, and garlic powder.\n"
            "3. Rub chicken with olive oil, then coat with the seasoning.\n"
            "4. Cook: High 3–4 hours OR Low 4–6 hours until fully cooked.\n\n"
            "JP:\n"
            "1. スロークッカーにチキンブロス（または水＋コンソメ）を入れる。\n"
            "2. 塩・オニオンパウダー・乾燥タイム・パプリカ・黒こしょう・ガーリックパウダーを混ぜる。\n"
            "3. 鶏むね肉にオリーブオイルを塗り、スパイスをまぶす。\n"
            "4. 強(High)で3〜4時間、または弱(Low)で4〜6時間加熱する。\n"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Moist slow cooker chicken breast (1 serving)"
            recipe.instructions = instructions
            recipe.servings = 1
            # Low 4h ကို default ထား (doc က 4–6h)
            recipe.cook_time_minutes = 240
            recipe.taste_profile = "Herby-Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Moist slow cooker chicken breast (1 serving)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=240,
                taste_profile="Herby-Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients ကို update-safe (ဟောင်းတွေဖျက်ပြီးပြန်ထည့်)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        #  Nutrition calc မပျက်အောင် "name" ကို English key တိတိကျကျထား
        items = [
            ("chicken breast", 200, "g"),
            ("chicken broth", 120, "ml"),
            ("olive oil", 1, "tsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("onion powder", 0.25, "tsp"),
            ("dried thyme", 0.25, "tsp"),
            ("paprika", 0.25, "tsp"),
            ("garlic powder", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated '{title}' (W-1)")

    # =========================
    # W-2 Baked Chicken Wings (1 serving)
    # =========================
    def create_w2_baked_chicken_wings_if_not_exists():
        title = "Baked Chicken Wings / ベイクドチキンウィング"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Preheat oven to 220°C (425°F).\n"
            "2. Toss chicken wings with baking powder, paprika, garlic powder, salt and pepper.\n"
            "3. Arrange wings on a rack-lined sheet.\n"
            "4. Bake 20 min, flip, bake another 20 min until crispy.\n"
            "5. Toss with sauce (buffalo / BBQ / sweet chili) and serve.\n\n"
            "JP:\n"
            "1. オーブンを220℃（425°F）に予熱する。\n"
            "2. 手羽先にベーキングパウダー、パプリカ、ガーリックパウダー、塩こしょうをまぶす。\n"
            "3. 網を敷いた天板に並べる。\n"
            "4. 20分焼いて裏返し、さらに20分焼いてカリッとさせる。\n"
            "5. お好みのソース（バッファロー/BBQ/スイートチリ）を絡めて完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Crispy oven-baked wings (1 serving)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 45   # preheat 포함 rough
            recipe.taste_profile = "Crispy-Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy oven-baked wings (1 serving)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Crispy-Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients reset (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Doc: 2 lbs wings + spices + sauce => 1 serving အဖြစ် ~500g wings
        items = [
            ("chicken wings", 500, "g"),
            ("baking powder", 1, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("garlic powder", 0.5, "tsp"),
            ("salt", 0.5, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("bbq sauce", 1, "tbsp"),        # any sauce you choose
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated '{title}' (W-2)")

    # =========================
    # W-3 Poulet Chasseur (1 serving)
    # =========================
    def create_w3_poulet_chasseur_if_not_exists():
        title = "Poulet Chasseur / 鶏のシャスール風"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Season chicken with salt and pepper.\n"
            "2. Brown chicken in olive oil, then remove.\n"
            "3. Sauté mushrooms, onions, and garlic in the same pan.\n"
            "4. Add flour and stir 1 min.\n"
            "5. Add white wine + chicken broth, then tomato paste and thyme.\n"
            "6. Return chicken, simmer until sauce thickens and chicken is cooked.\n"
            "7. Garnish with parsley.\n\n"
            "JP:\n"
            "1. 鶏肉に塩こしょうをする。\n"
            "2. オリーブオイルで鶏肉を焼き色がつくまで焼き、一旦取り出す。\n"
            "3. 同じフライパンでマッシュルーム、玉ねぎ、にんにくを炒める。\n"
            "4. 小麦粉を加えて1分炒める。\n"
            "5. 白ワインとチキンブロスを加え、トマトペーストとタイムを入れる。\n"
            "6. 鶏肉を戻して煮込み、鶏に火を通しソースにとろみを付ける。\n"
            "7. パセリを散らす。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "French-style chicken with mushrooms & wine sauce (1 serving)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 40
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="French-style chicken with mushrooms & wine sauce (1 serving)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=40,
                taste_profile="Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients reset (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Doc base (4 servings): 4 chicken thighs, 1/2 lb mushrooms, 1 onion, etc. -> 1 serving scale = 1/4 :contentReference[oaicite:1]{index=1}
        items = [
            ("chicken thigh", 1, "piece"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("olive oil", 0.5, "tbsp"),

            ("mushrooms", 56, "g"),          # 1/4 of 227g
            ("onion", 0.25, "piece"),
            ("garlic", 1, "clove"),

            ("flour", 0.5, "tbsp"),
            ("white wine", 0.25, "cup"),
            ("chicken broth", 0.5, "cup"),
            ("tomato paste", 0.5, "tbsp"),
            ("dried thyme", 0.25, "tsp"),
            ("parsley", 2, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated '{title}' (W-3)")

    # =========================
    # W-4 Poulet Basquaise (1 serving)
    # =========================
    def create_w4_poulet_basquaise_if_not_exists():
        title = "Poulet Basquaise / 鶏のバスク風煮込み"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Season chicken with salt and pepper.\n"
            "2. Sear chicken in olive oil until browned; remove.\n"
            "3. Sauté onion and bell peppers until softened.\n"
            "4. Add garlic, then tomatoes and paprika; simmer.\n"
            "5. Return chicken, cover and simmer until cooked through.\n"
            "6. Finish with herbs and serve.\n\n"
            "JP:\n"
            "1. 鶏肉に塩こしょうをする。\n"
            "2. オリーブオイルで鶏肉を焼き色がつくまで焼き、一旦取り出す。\n"
            "3. 玉ねぎとパプリカ（赤・緑など）を炒めてしんなりさせる。\n"
            "4. にんにくを加え、トマトとパプリカパウダーを入れて煮る。\n"
            "5. 鶏肉を戻し、蓋をして火が通るまで煮込む。\n"
            "6. 仕上げにハーブを加え、盛り付ける。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Basque-style chicken stew with peppers & tomato (1 serving)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 50
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Basque-style chicken stew with peppers & tomato (1 serving)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=50,
                taste_profile="Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # ingredients reset (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Doc base (4 servings): chicken thighs + onion + peppers + tomatoes etc. -> 1/4 scale :contentReference[oaicite:1]{index=1}
        items = [
            ("chicken thigh", 1, "piece"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("olive oil", 0.5, "tbsp"),

            ("onion", 0.25, "piece"),
            ("red bell pepper", 0.5, "piece"),
            ("green bell pepper", 0.5, "piece"),
            ("garlic", 1, "clove"),

            ("tomatoes", 100, "g"),          # canned/crushed substitute
            ("paprika", 0.5, "tsp"),
            ("dried thyme", 0.25, "tsp"),
            ("parsley", 2, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated '{title}' (W-4)")

    # =========================
    # W-5 Arroz con Pollo (1 serving)
    # =========================
    def create_arroz_con_pollo_if_not_exists():
        title = "Arroz con Pollo / アロス・コン・ポヨ（鶏肉とライスの炊き込み）"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Season and brown the chicken in a pot, then remove.\n"
            "2. Sauté onion and bell pepper (sofrito base).\n"
            "3. Add rice and toast briefly.\n"
            "4. Return chicken, add chicken stock, bring to boil.\n"
            "5. Cover and simmer until rice is tender.\n"
            "6. Rest 5–10 minutes, then fluff and serve.\n\n"
            "JP:\n"
            "1. 鶏肉に塩こしょうをして鍋で焼き色を付け、一旦取り出す。\n"
            "2. 同じ鍋で玉ねぎ・パプリカを炒めてソフリートを作る。\n"
            "3. 米を加えて軽く炒め（米を油でコーティング）する。\n"
            "4. 鶏肉を戻し、チキンストックを入れて沸騰させる。\n"
            "5. ふたをして弱火で炊き、米が柔らかくなるまで煮る。\n"
            "6. 火を止めて5〜10分蒸らし、ほぐして盛り付ける。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "One-pot chicken and rice (1 serving)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 50
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="One-pot chicken and rice (1 serving)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=50,
                taste_profile="Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # reset ingredients (safe update)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: key names are kept simple to match nutrition_master keys easily
        items = [
            ("chicken thigh", 200, "g"),
            ("rice", 80, "g"),
            ("onion", 0.5, "piece"),
            ("bell pepper", 0.5, "piece"),
            ("olive oil", 1, "tbsp"),
            ("chicken stock", 250, "ml"),
            ("cumin", 0.5, "tsp"),
            ("salt", 0.25, "tsp"),
            ("pepper", 0.25, "tsp"),
            ("garlic powder", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # total_calories ကို NULL မဖြစ်စေဖို့ (calc script မသုံးခင်) 0 သတ်မှတ်ထားပေး
        # နောက်မှ calc_calories.py (သို့) calories updater ကို run လုပ်ပြီး အမှန်တကယ်တွက်ခိုင်းမယ်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated recipe '{title}'")

    # =========================
    # W-6 Pollo alla Cacciatora (Italian Hunter-Style Chicken) (1 serving)
    # =========================
    def create_pollo_alla_cacciatora_if_not_exists():
        title = "Pollo alla Cacciatora / 鶏肉のカチャトーラ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1. Season and brown the chicken in olive oil, then remove.\n"
            "2. Sauté soffritto (onion, carrot, celery) until soft.\n"
            "3. Add garlic, then deglaze with red wine and reduce.\n"
            "4. Add crushed tomatoes + rosemary + sage, return chicken.\n"
            "5. Cover and simmer 30–45 min until tender.\n"
            "6. Stir in olives/capers, adjust salt & pepper.\n"
            "7. Garnish with parsley and serve.\n\n"
            "JP:\n"
            "1. 鶏肉に塩こしょうをしてオリーブ油で焼き色をつけ、一度取り出す。\n"
            "2. 玉ねぎ・にんじん・セロリ（ソフリット）を炒めて柔らかくする。\n"
            "3. にんにくを加え、赤ワインでデグレーズして少し煮詰める。\n"
            "4. トマト（つぶし）＋ローズマリー＋セージを入れ、鶏肉を戻す。\n"
            "5. ふたをして弱火で30〜45分煮込み、柔らかくする。\n"
            "6. オリーブやケッパーを加え、味を整える。\n"
            "7. パセリを散らして完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Rustic Italian hunter-style chicken stew (1 serving / 一人前)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 60
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Italian"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Rustic Italian hunter-style chicken stew (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=60,
                taste_profile="Savory",
                cuisine_type="Italian",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # clean old ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: kcal は calc_calories.py 側で計算される想定（NutritionMaster が必要）
        items = [
            ("chicken thigh", 250, "g"),
            ("olive oil", 1, "tbsp"),
            ("onion", 0.5, "piece"),
            ("carrot", 0.5, "piece"),
            ("celery", 0.5, "stalk"),
            ("garlic", 1, "clove"),
            ("red wine", 60, "ml"),
            ("crushed tomatoes", 200, "g"),
            ("rosemary", 0.5, "tsp"),
            ("sage", 0.25, "tsp"),
            ("black olives", 30, "g"),
            ("capers", 1, "tsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("parsley", 1, "tsp"),
        ]


        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}'")

    # =========================
    # W-7 Creamy Spinach Chicken (1 serving)  ※Western
    # =========================
    def create_w7_creamy_spinach_chicken_if_not_exists():
        title = "Creamy Spinach Chicken / クリーミーほうれん草チキン"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Season chicken with salt, pepper, and paprika.\n"
            "2. Pan-sear in olive oil until golden and cooked through. Remove.\n"
            "3. In the same skillet, sauté garlic briefly.\n"
            "4. Add chicken broth to deglaze, then add heavy cream and Parmesan.\n"
            "5. Simmer to thicken slightly, then add spinach and wilt.\n"
            "6. Return chicken, coat with sauce, simmer 1-2 min, serve.\n\n"
            "JP:\n"
            "1. 鶏肉に塩・こしょう・パプリカを振る。\n"
            "2. オリーブオイルで焼き色がつくまで焼き、火が通ったら取り出す。\n"
            "3. 同じフライパンでにんにくを軽く炒める。\n"
            "4. ブロスでデグレーズし、生クリームとパルメザンを加える。\n"
            "5. 少しとろみが出るまで煮て、ほうれん草を加えてしんなりさせる。\n"
            "6. 鶏肉を戻してソースを絡め、1〜2分温めて完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Creamy skillet chicken with spinach (1 serving / 一人前)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 25
            recipe.taste_profile = "Creamy-Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Creamy skillet chicken with spinach (1 serving / 一人前)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=25,
                taste_profile="Creamy-Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: kcal計算を壊さないため、nameは英語keyのみ（/ を入れない）
        items = [
            ("chicken breast", 200, "g"),
            ("olive oil", 10, "ml"),
            ("salt", 1.0, "g"),
            ("black pepper", 0.5, "g"),
            ("paprika", 1.0, "g"),
            ("garlic", 6, "g"),
            ("chicken broth", 80, "ml"),
            ("heavy cream", 60, "ml"),
            ("parmesan cheese", 15, "g"),
            ("spinach", 80, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # NULL防止（calc_calories.py が後で上書きする想定）
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (W-7)")

    # =========================
    # W-8 Homemade Chicken Nuggets (1 serving)  ※Western
    # =========================
    def create_w8_homemade_chicken_nuggets_if_not_exists():
        title = "Homemade Chicken Nuggets / 自家製チキンナゲット"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Cut chicken into nugget-size pieces and season.\n"
            "2. Prepare breading: flour, beaten egg, and breadcrumbs.\n"
            "3. Coat chicken: flour → egg → breadcrumbs.\n"
            "4. Bake: 200°C for 15–20 min (flip halfway), OR pan-fry 3–4 min/side.\n"
            "5. Serve with ketchup / honey mustard / BBQ.\n\n"
            "JP:\n"
            "1. 鶏肉を一口大に切り、塩こしょう等で下味をつける。\n"
            "2. 衣を用意：小麦粉、溶き卵、パン粉。\n"
            "3. 鶏肉に 小麦粉→卵→パン粉 の順で衣を付ける。\n"
            "4. 焼く：200°Cで15〜20分（途中で返す）または揚げ焼き（片面3〜4分）。\n"
            "5. お好みのソースで食べる。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Crispy homemade nuggets (1 serving / 一人前)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 25
            recipe.taste_profile = "Crispy-Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Crispy homemade nuggets (1 serving / 一人前)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=25,
                taste_profile="Crispy-Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: kcal計算を壊さないため、nameは英語keyのみ（/ を入れない）
        items = [
            ("chicken breast", 200, "g"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("garlic powder", 0.25, "tsp"),
            ("paprika", 0.25, "tsp"),
            ("flour", 30, "g"),
            ("egg", 50, "g"),
            ("breadcrumbs", 40, "g"),
            ("oil", 1, "tbsp"),  # for pan-fry (if baking, you can set 0)
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # NULL防止（calc_calories.py が後で上書きする想定）
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (W-8)")
    # =========================
    # W-9 Pesto Pasta with Chicken (1 serving) ※Western
    # =========================
    def create_w9_pesto_pasta_with_chicken_if_not_exists():
        title = "Pesto Pasta with Chicken / チキンのペストパスタ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Boil pasta in salted water until al dente. Reserve a little pasta water, then drain.\n"
            "2. Season chicken with salt and pepper. Pan-sear/grill until cooked through.\n"
            "3. Slice chicken.\n"
            "4. Toss hot pasta + chicken + pesto. Add a splash of reserved pasta water to loosen.\n"
            "5. Serve with extra cheese and black pepper.\n\n"
            "JP:\n"
            "1. パスタを塩ゆでしてアルデンテにし、ゆで汁を少し取ってから湯切り。\n"
            "2. 鶏肉に塩こしょうして焼き、火を通す。\n"
            "3. 鶏肉を切る。\n"
            "4. 温かいパスタと鶏肉をペストで和え、ゆで汁を少し加えてなじませる。\n"
            "5. 仕上げにチーズと黒こしょう。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Basil pesto pasta with chicken (1 serving / 一人前)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 25
            recipe.taste_profile = "Herby-Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Basil pesto pasta with chicken (1 serving / 一人前)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=25,
                taste_profile="Herby-Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update-safe: reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: kcal計算を壊さないため、nameは英語keyのみ（/ を入れない）
        # pesto は nutrition_master に無い可能性があるので「pesto」keyを追加すると計算が安定します（下に追記あり）
        items = [
            ("pasta", 80, "g"),
            ("chicken breast", 180, "g"),
            ("pesto", 30, "g"),
            ("olive oil", 5, "ml"),
            ("cheese", 15, "g"),
            ("salt", 0.25, "tsp"),
            ("pepper", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # NULL防止（calc_calories.py が後で上書きする想定）
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (W-9)")

    # =========================
    # W-10 Chicken Caesar Wrap (1 serving) ※Western
    # =========================
    def create_w10_chicken_caesar_wrap_if_not_exists():
        title = "Chicken Caesar Wrap / チキンシーザーラップ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Season chicken with salt and pepper.\n"
            "2. Grill or pan-sear until cooked through, then slice.\n"
            "3. Toss lettuce with Caesar dressing and Parmesan.\n"
            "4. Warm tortilla, add lettuce mix and chicken.\n"
            "5. Roll tightly and serve.\n\n"
            "JP:\n"
            "1. 鶏肉に塩こしょうする。\n"
            "2. 焼いて火を通し、スライスする。\n"
            "3. レタスをシーザードレッシングとパルメザンで和える。\n"
            "4. トルティーヤを温め、レタスと鶏肉をのせる。\n"
            "5. しっかり巻いて完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Fresh Caesar-style chicken wrap (1 serving / 一人前)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 15
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Western"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Fresh Caesar-style chicken wrap (1 serving / 一人前)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=15,
                taste_profile="Savory",
                cuisine_type="Western",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        # update-safe: reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: kcal計算を壊さないため、nameは英語keyのみ（/ を入れない）
        items = [
            ("tortilla", 1, "piece"),
            ("chicken breast", 150, "g"),
            ("lettuce", 60, "g"),
            ("caesar dressing", 20, "g"),
            ("parmesan cheese", 10, "g"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("olive oil", 5, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # NULL防止（calc_calories.py が後で上書きする想定）
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (W-10)")

    # =========================
    # I-1 Chicken Korma (1 serving) - FIXED (NOT NULL instructions)
    # =========================
    def create_chicken_korma_if_not_exists():
        title = "Chicken Korma / チキンコルマ"

        #  instructions ကိုအရင် define
        instructions_text = (
            "EN:\n"
            "Marinate (30 min–4 hrs): Mix yogurt + ginger-garlic paste + salt + turmeric + chili powder. Coat chicken.\n"
            "1) Roast cashews + poppy seeds + whole spices. Blend with onion + coconut + water.\n"
            "2) Heat ghee/oil. Add bay leaf + cumin. Add onion and caramelize.\n"
            "3) Add paste + green chili, cook until fragrant.\n"
            "4) Add chicken + coriander powder.\n"
            "5) Add water, simmer until tender.\n"
            "6) Finish with cream + garam masala + sugar. Garnish cilantro.\n\n"
            "JP:\n"
            "下味（30分〜4時間）: ヨーグルト＋生姜にんにく＋塩＋ターメリック＋チリで鶏肉を漬ける。\n"
            "1) カシューナッツ＋ポピー＋スパイスを炒って、玉ねぎ＋ココナッツ＋水でペースト化。\n"
            "2) ギー/油でローリエ＋クミン→玉ねぎを飴色。\n"
            "3) ペースト＋青唐辛子を炒める。\n"
            "4) 鶏肉＋コリアンダー粉を入れる。\n"
            "5) 水を加えて煮込む。\n"
            "6) クリーム＋ガラムマサラ＋砂糖で仕上げ、香菜を散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            #  create တုန်းက NOT NULL fields ကိုအကုန်ထည့်ပြီး create
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Creamy Mughlai-style chicken korma (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=55,
                taste_profile="Creamy-Mild",
                cuisine_type="Indian",
                is_child_friendly=True,
            )
            db.session.add(recipe)
            db.session.flush()  #  now safe (instructions not null)

        #  update fields (exists case)
        recipe.description = "Creamy Mughlai-style chicken korma (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 55
        recipe.taste_profile = "Creamy-Mild"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = True

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        items = [
            ("chicken thigh", 125, "g"),
            ("yogurt", 0.125, "cup"),
            ("ginger-garlic paste", 0.75, "tsp"),
            ("salt", 0.25, "tsp"),
            ("turmeric powder", 0.125, "tsp"),
            ("red chili powder", 0.25, "tsp"),

            ("onion", 0.5, "piece"),
            ("cashews", 1.0, "tbsp"),
            ("poppy seeds", 0.75, "tsp"),
            ("desiccated coconut", 0.75, "tsp"),
            ("cardamom", 1, "piece"),
            ("cinnamon", 0.25, "tsp"),
            ("cloves", 1, "piece"),

            ("ghee", 0.75, "tbsp"),
            ("bay leaf", 1, "piece"),
            ("cumin seeds", 0.25, "tsp"),
            ("green chili", 0.5, "piece"),
            ("coriander powder", 0.25, "tsp"),
            ("garam masala", 0.125, "tsp"),
            ("heavy cream", 1.0, "tbsp"),
            ("sugar", 0.25, "tsp"),
            ("cilantro", 0.5, "tbsp"),
            ("water", 0.5, "cup"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # avoid NULL
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}'")

    # =========================
    # I-2 Chicken Tikka Masala (1 serving)
    # =========================
    def create_i2_chicken_tikka_masala_if_not_exists():
        title = "Chicken Tikka Masala / チキンティッカマサラ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "Marinate (at least 1 hour, best 4 hrs/overnight): Mix yogurt + ginger-garlic paste + lemon + spices + oil. Coat chicken.\n"
            "1) Cook chicken (grill/oven/pan) until lightly charred and cooked through.\n"
            "2) Sauce: sauté onion in ghee/butter until golden.\n"
            "3) Add ginger-garlic paste, then spices (paprika, cumin, garam masala, coriander, turmeric).\n"
            "4) Add crushed tomatoes + sugar; simmer until thick.\n"
            "5) Lower heat, add cream; do not boil hard.\n"
            "6) Add chicken into sauce, simmer 2–3 min. Garnish cilantro.\n\n"
            "JP:\n"
            "下味（最低1時間、理想は4時間〜一晩）: ヨーグルト＋生姜にんにく＋レモン＋スパイス＋油を混ぜ、鶏肉を漬ける。\n"
            "1) 鶏肉をグリル/オーブン/フライパンで焼き、軽く焦げ目を付けて火を通す。\n"
            "2) ソース: ギー/バターで玉ねぎを飴色まで炒める。\n"
            "3) 生姜にんにくを入れ、スパイス（パプリカ/クミン/ガラムマサラ/コリアンダー/ターメリック）を加える。\n"
            "4) トマト＋砂糖を入れて煮詰め、とろみを付ける。\n"
            "5) 弱火にしてクリームを加える（強く沸騰させない）。\n"
            "6) 鶏肉をソースに入れて2〜3分煮て、香菜を散らす。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            #  create with NOT NULL fields
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Indian creamy tomato chicken curry (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,   # active cooking time (marination excluded)
                taste_profile="Creamy-Spicy",
                cuisine_type="Indian",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        #  always update fields (fix instructions NULL for existing recipe)
        recipe.description = "Indian creamy tomato chicken curry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 45
        recipe.taste_profile = "Creamy-Spicy"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = False

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Keep ingredient.name = English keys only (nutrition_master matching)
        items = [
            # chicken + marinade
            ("chicken thigh", 130, "g"),
            ("yogurt", 0.125, "cup"),
            ("ginger-garlic paste", 0.75, "tsp"),
            ("lemon juice", 0.75, "tsp"),
            ("salt", 0.25, "tsp"),
            ("kashmiri chili powder", 0.25, "tsp"),
            ("turmeric powder", 0.125, "tsp"),
            ("garam masala", 0.25, "tsp"),
            ("ground cumin", 0.25, "tsp"),
            ("oil", 0.75, "tsp"),

            # sauce
            ("ghee", 0.5, "tbsp"),
            ("onion", 0.5, "piece"),
            ("ginger-garlic paste", 0.75, "tsp"),
            ("green chili", 0.5, "piece"),
            ("paprika", 0.5, "tsp"),
            ("ground cumin", 0.25, "tsp"),
            ("garam masala", 0.5, "tsp"),
            ("coriander powder", 0.25, "tsp"),
            ("turmeric powder", 0.125, "tsp"),
            ("crushed tomatoes", 200, "g"),
            ("sugar", 0.25, "tsp"),
            ("heavy cream", 0.25, "cup"),
            ("water", 0.25, "cup"),
            ("cilantro", 0.5, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # prevent NULL (calc_calories.py will overwrite later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-2)")

    # =========================
    # i-3: Slow-Cooker Coconut Curry Chicken (1 serving)
    # =========================
    def create_slow_cooker_coconut_curry_chicken_if_not_exists():
        title = "Slow-Cooker Coconut Curry Chicken / ココナッツカレーチキン（スロークッカー）"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1. Put onion, bell pepper, garlic, and ginger into the slow cooker.\n"
            "2. Place chicken on top.\n"
            "3. Mix coconut milk, broth, spices, brown sugar, tomato paste, and fish sauce; pour over.\n"
            "4. Cook LOW 4–5 hours or HIGH 2–3 hours.\n"
            "5. Shred chicken, return to pot.\n"
            "6. Add peas + lime juice, rest 10–15 min.\n"
            "7. Salt to taste and serve (rice optional).\n\n"
            "JP:\n"
            "1. スロークッカーに玉ねぎ・パプリカ・にんにく・しょうがを入れる。\n"
            "2. その上に鶏肉をのせる。\n"
            "3. ココナッツミルク、ブロス、スパイス、砂糖、トマトペースト、ナンプラーを混ぜて注ぐ。\n"
            "4. LOWで4〜5時間（またはHIGHで2〜3時間）加熱する。\n"
            "5. 鶏肉をほぐして鍋に戻す。\n"
            "6. 仕上げにグリーンピースとライム汁を入れ、10〜15分蒸らす。\n"
            "7. 塩で味を整えて完成（ご飯はお好み）。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            #  update fields (IMPORTANT: instructions too!)
            recipe.description = "Coconut curry chicken (slow-cooker style) / 1 serving"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 300  # 5 hours (LOW) as main setting
            recipe.taste_profile = "Curry-Creamy"
            recipe.cuisine_type = "Indian"
            recipe.is_child_friendly = False

            #  delete old ingredients then re-insert
            Ingredient.query.filter_by(recipe_id=recipe.id).delete()
            db.session.flush()

        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Coconut curry chicken (slow-cooker style) / 1 serving",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=300,  # 5 hours (LOW)
                taste_profile="Curry-Creamy",
                cuisine_type="Indian",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Original was ~2 servings -> scaled down (simple, practical amounts)
        items = [
            ("chicken thigh", 120, "g"),
            ("coconut milk", 0.375, "cup"),
            ("chicken broth", 0.25, "cup"),
            ("onion", 0.25, "piece"),
            ("garlic", 1, "piece"),
            ("ginger", 0.5, "tsp"),
            ("red bell pepper", 0.25, "piece"),
            ("curry powder", 2.25, "tsp"),
            ("turmeric", 0.25, "tsp"),
            ("ground coriander", 0.25, "tsp"),
            ("cayenne pepper", 0.125, "tsp"),
            ("brown sugar", 0.75, "tsp"),
            ("tomato paste", 1.5, "tsp"),
            ("fish sauce", 0.75, "tsp"),
            ("frozen peas", 0.25, "cup"),
            ("lime", 0.25, "piece"),
            ("salt", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  total_calories NULL မဖြစ်အောင် (calc_calories.py နဲ့ နောက်မှ update ဖြစ်မယ်)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (i-3)")

    # =========================
    # I-4 Butter Chicken (1 serving)
    # =========================
    def create_i4_butter_chicken_if_not_exists():
        title = "Butter Chicken / バターチキン"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "Marinate (30 min–overnight): yogurt + ginger-garlic paste + lemon + spices. Coat chicken.\n"
            "1) Cook chicken (pan/oven) until lightly browned; set aside.\n"
            "2) Sauce: melt butter, sauté onion (or just ginger-garlic) until fragrant.\n"
            "3) Add spices + tomato puree; simmer until thick.\n"
            "4) Blend smooth (optional).\n"
            "5) Add cream + a little sugar; keep heat low (do not boil hard).\n"
            "6) Add chicken and simmer 5–8 min. Finish with kasuri methi if you have.\n\n"
            "JP:\n"
            "下味（30分〜一晩）: ヨーグルト＋生姜にんにく＋レモン＋スパイスで鶏肉を漬ける。\n"
            "1) 鶏肉を焼いて軽く焼き色を付け、取り出す。\n"
            "2) ソース: バターで玉ねぎ（または生姜にんにく）を炒める。\n"
            "3) スパイス＋トマトピューレを入れて煮詰める。\n"
            "4) （任意）ミキサーでなめらかにする。\n"
            "5) クリーム＋少量の砂糖を加え、弱火で温める（強く沸騰させない）。\n"
            "6) 鶏肉を戻して5〜8分煮て完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Creamy tomato butter chicken (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=45,
                taste_profile="Creamy-Savory",
                cuisine_type="Indian",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        #  always set fields (fix: instructions NULL for existing recipe)
        recipe.description = "Creamy tomato butter chicken (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 45
        recipe.taste_profile = "Creamy-Savory"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = False

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Keep ingredient.name = English keys only (nutrition_master matching)
        items = [
            ("chicken thigh", 160, "g"),
            ("yogurt", 0.125, "cup"),
            ("ginger-garlic paste", 1.0, "tsp"),
            ("lemon juice", 1.0, "tsp"),
            ("salt", 0.25, "tsp"),
            ("turmeric powder", 0.125, "tsp"),
            ("garam masala", 0.5, "tsp"),
            ("ground cumin", 0.25, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("oil", 1.0, "tsp"),

            ("butter", 1.0, "tbsp"),
            ("onion", 0.5, "piece"),
            ("tomato puree", 0.5, "cup"),
            ("heavy cream", 0.25, "cup"),
            ("sugar", 0.25, "tsp"),
            ("water", 0.25, "cup"),
            ("cilantro", 0.5, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # prevent NULL (calc_calories.py will overwrite later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-4)")

    # =========================
    # I-5 Chicken Biryani (1 serving)
    # =========================
    def create_i5_chicken_biryani_if_not_exists():
        title = "Chicken Biryani / チキンビリヤニ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Rinse basmati rice and soak 20–30 min.\n"
            "2) Marinate chicken with yogurt + ginger-garlic + spices + salt.\n"
            "3) Cook masala: sauté onion in ghee/oil until golden, add tomato + spices.\n"
            "4) Add chicken and cook until mostly done.\n"
            "5) Parboil rice (70% cooked).\n"
            "6) Layer: chicken masala + rice. Top with fried onion + mint/cilantro.\n"
            "7) Add a little water, cover and steam (dum) 10–15 min.\n\n"
            "JP:\n"
            "1) バスマティ米を洗い、20〜30分浸水。\n"
            "2) 鶏肉をヨーグルト＋生姜にんにく＋スパイス＋塩で下味。\n"
            "3) マサラ: ギー/油で玉ねぎを炒め、トマト＋スパイスを加える。\n"
            "4) 鶏肉を加えて火を通し、ほぼ仕上げる。\n"
            "5) 米を7割ほど茹でる（パーボイル）。\n"
            "6) 鶏マサラ→米の順に重ね、フライドオニオン＋ミント/香菜。\n"
            "7) 少量の水を入れ、ふたをして弱火で10〜15分蒸らす（ダム）。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Fragrant layered rice with spiced chicken (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=70,
                taste_profile="Spicy-Fragrant",
                cuisine_type="Indian",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        #  always set fields (fix: instructions NULL when already exists)
        recipe.description = "Fragrant layered rice with spiced chicken (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 70
        recipe.taste_profile = "Spicy-Fragrant"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = False

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Keys are English-only to match nutrition_master normalization/calc
        items = [
            ("basmati rice", 90, "g"),
            ("chicken thigh", 180, "g"),
            ("yogurt", 0.125, "cup"),
            ("ginger-garlic paste", 1.0, "tsp"),
            ("salt", 0.3, "tsp"),
            ("turmeric powder", 0.25, "tsp"),
            ("garam masala", 0.5, "tsp"),
            ("ground cumin", 0.5, "tsp"),
            ("coriander powder", 0.5, "tsp"),
            ("red chili powder", 0.5, "tsp"),

            ("ghee", 1.0, "tbsp"),
            ("onion", 0.75, "piece"),
            ("tomato", 120, "g"),
            ("mint", 1.0, "tbsp"),
            ("cilantro", 1.0, "tbsp"),

            # whole spices (small impact on kcal but good for completeness)
            ("bay leaf", 1, "piece"),
            ("cardamom", 1, "piece"),
            ("cinnamon", 0.25, "tsp"),
            ("cloves", 2, "piece"),

            ("water", 1.0, "cup"),
            ("lemon juice", 1.0, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # prevent NULL (calc_calories.py will overwrite later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-5)")

    # =========================
    # I-6 Chicken Vindaloo (1 serving)
    # =========================
    def create_i6_chicken_vindaloo_if_not_exists():
        title = "Chicken Vindaloo / チキンビンダルー"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Marinate chicken with vinegar + ginger-garlic + spices + salt (30 min–overnight).\n"
            "2) Sauté onion in oil until golden.\n"
            "3) Add vindaloo paste/spices and cook until fragrant.\n"
            "4) Add chicken, sear 4–5 min.\n"
            "5) Add tomatoes + water, simmer until chicken is tender.\n"
            "6) Adjust salt and vinegar, serve with rice.\n\n"
            "JP:\n"
            "1) 鶏肉を酢＋生姜にんにく＋スパイス＋塩で下味（30分〜一晩）。\n"
            "2) 油で玉ねぎを炒め、飴色にする。\n"
            "3) ビンダルーのペースト/スパイスを入れて香りを出す。\n"
            "4) 鶏肉を加えて4〜5分焼き付ける。\n"
            "5) トマト＋水を加え、鶏肉が柔らかくなるまで煮込む。\n"
            "6) 塩と酢で味を調整し、ご飯と一緒に。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Tangy spicy Goan-style curry (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=55,
                taste_profile="Tangy-Spicy",
                cuisine_type="Indian",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        #  always update fields
        recipe.description = "Tangy spicy Goan-style curry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 55
        recipe.taste_profile = "Tangy-Spicy"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = False

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 200, "g"),
            ("onion", 0.5, "piece"),
            ("tomato", 150, "g"),
            ("oil", 1.0, "tbsp"),
            ("ginger-garlic paste", 1.0, "tsp"),
            ("white vinegar", 2.0, "tsp"),
            ("salt", 0.3, "tsp"),
            ("ground cumin", 0.5, "tsp"),
            ("coriander powder", 0.5, "tsp"),
            ("turmeric powder", 0.25, "tsp"),
            ("red chili powder", 0.75, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("sugar", 0.25, "tsp"),
            ("water", 0.5, "cup"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # prevent NULL (calc_calories.py overwrites later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-6)")

    # =========================
    # I-7 Chicken Saag (1 serving)
    # =========================
    def create_i7_chicken_saag_if_not_exists():
        title = "Chicken Saag / チキンサグ（ほうれん草カレー）"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Sauté onion in oil/ghee until soft.\n"
            "2) Add ginger-garlic paste, then spices (cumin, coriander, turmeric, chili).\n"
            "3) Add chicken and sear 4–5 min.\n"
            "4) Add spinach (or spinach puree) + a little water; simmer until chicken is tender.\n"
            "5) Finish with cream (optional) and garam masala. Serve with rice.\n\n"
            "JP:\n"
            "1) 油/ギーで玉ねぎを炒める。\n"
            "2) 生姜にんにく→スパイス（クミン/コリアンダー/ターメリック/チリ）を加える。\n"
            "3) 鶏肉を入れて4〜5分焼き付ける。\n"
            "4) ほうれん草（またはピューレ）＋少量の水を加え、鶏肉が柔らかくなるまで煮る。\n"
            "5) 仕上げにクリーム（任意）＋ガラムマサラ。ご飯と一緒に。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Spinach-based Indian chicken curry (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=40,
                taste_profile="Savory",
                cuisine_type="Indian",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        #  always update fields
        recipe.description = "Spinach-based Indian chicken curry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 40
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = False

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 200, "g"),
            ("spinach", 150, "g"),
            ("onion", 0.5, "piece"),
            ("ginger-garlic paste", 1.0, "tsp"),
            ("oil", 1.0, "tbsp"),
            ("ground cumin", 0.5, "tsp"),
            ("coriander powder", 0.5, "tsp"),
            ("turmeric powder", 0.25, "tsp"),
            ("red chili powder", 0.5, "tsp"),
            ("garam masala", 0.5, "tsp"),
            ("heavy cream", 1.0, "tbsp"),
            ("salt", 0.3, "tsp"),
            ("water", 0.25, "cup"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # prevent NULL (calc_calories.py overwrites later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-7)")

    # =========================
    # I-8 Chicken Shawarma Bowl (1 serving)
    # =========================
    def create_i8_chicken_shawarma_bowl_if_not_exists():
        title = "Chicken Shawarma Bowl / チキンシャワルマボウル"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Mix shawarma spice (cumin, paprika, turmeric, coriander, garlic) with yogurt/lemon and oil.\n"
            "2) Coat chicken and marinate 30 min (best 2–4 hrs).\n"
            "3) Pan-sear or grill chicken until cooked through, then slice.\n"
            "4) Bowl: add cooked rice, salad (cucumber/tomato), and chicken.\n"
            "5) Top with yogurt sauce and serve.\n\n"
            "JP:\n"
            "1) スパイス（クミン/パプリカ/ターメリック/コリアンダー/にんにく）をヨーグルト/レモン/油と混ぜる。\n"
            "2) 鶏肉に絡めて30分漬ける（理想は2〜4時間）。\n"
            "3) 焼いて火を通し、スライスする。\n"
            "4) ボウルにご飯、サラダ（きゅうり/トマト）、鶏肉を盛る。\n"
            "5) ヨーグルトソースをかけて完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Spiced chicken bowl with rice and yogurt sauce (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=30,
                taste_profile="Spiced-Savory",
                cuisine_type="Indian",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        #  always update fields (fix instructions NULL)
        recipe.description = "Spiced chicken bowl with rice and yogurt sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 30
        recipe.taste_profile = "Spiced-Savory"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = True

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 180, "g"),
            ("yogurt", 0.125, "cup"),
            ("lemon juice", 2.0, "tsp"),
            ("oil", 1.0, "tbsp"),
            ("salt", 0.3, "tsp"),
            ("ground cumin", 0.5, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("turmeric powder", 0.25, "tsp"),
            ("coriander powder", 0.5, "tsp"),
            ("garlic powder", 0.25, "tsp"),

            ("cooked rice (serving)", 1, "piece"),   # use your existing key
            ("cucumber", 80, "g"),
            ("tomato", 120, "g"),
            ("lettuce", 40, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # prevent NULL (calc_calories.py overwrites later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-8)")

    # =========================
    # I-9 Mango Chicken Curry (1 serving)
    # =========================
    def create_i9_mango_chicken_curry_if_not_exists():
        title = "Mango Chicken Curry / マンゴーチキンカレー"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Marinate chicken with lemon juice, curry powder, and salt (15–30 min).\n"
            "2) Sauté onion + bell pepper 5–7 min. Add garlic + ginger + chili 1 min.\n"
            "3) Add curry powder + turmeric and bloom 30–60 sec.\n"
            "4) Add chicken and sear 5–6 min.\n"
            "5) Add coconut milk + mango puree + fish sauce/soy sauce + sugar. Simmer low 10–15 min.\n"
            "6) Adjust taste (lime/fish sauce/salt/water). Garnish mango + cilantro. Serve with rice.\n\n"
            "JP:\n"
            "1) 鶏肉をレモン汁＋カレー粉＋塩で15〜30分下味。\n"
            "2) 玉ねぎ＋パプリカを5〜7分炒め、にんにく＋しょうが＋唐辛子を1分。\n"
            "3) カレー粉＋ターメリックを入れて30〜60秒香り出し。\n"
            "4) 鶏肉を入れて5〜6分焼き付ける。\n"
            "5) ココナッツミルク＋マンゴーピューレ＋ナンプラー/醤油＋砂糖を加え、弱火で10〜15分煮る。\n"
            "6) 味見して調整（ライム/ナンプラー/塩/水）。マンゴー＋香菜をのせ、ご飯と一緒に。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            #  create with NOT NULL fields (instructions required)
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Sweet-savory mango + coconut curry (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=35,   # active cooking time (marinate excluded)
                taste_profile="Sweet-Savory",
                cuisine_type="Indian",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        #  always update fields (fix instructions NULL when already exists)
        recipe.description = "Sweet-savory mango + coconut curry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 35
        recipe.taste_profile = "Sweet-Savory"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = True

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Source serves 4 -> divide by 4 :contentReference[oaicite:1]{index=1}
        items = [
            # Chicken & Marinade
            ("chicken thigh", 175, "g"),
            ("lemon juice", 0.75, "tsp"),
            ("curry powder", 0.25, "tsp"),
            ("salt", 0.125, "tsp"),

            # Curry sauce
            ("coconut oil", 0.75, "tsp"),
            ("onion", 0.25, "piece"),
            ("red bell pepper", 0.25, "piece"),
            ("garlic", 1, "piece"),
            ("ginger", 0.75, "tsp"),
            ("thai chili", 0.5, "piece"),
            ("curry powder", 1.5, "tsp"),
            ("turmeric powder", 0.25, "tsp"),
            ("coconut milk", 100, "ml"),
            ("mango puree", 0.25, "cup"),
            ("fish sauce", 0.75, "tsp"),
            ("brown sugar", 0.25, "tsp"),

            # Garnish/serve (optional)
            ("mango", 0.125, "piece"),
            ("cilantro", 1.0, "tbsp"),
            ("lime", 0.25, "piece"),
            ("cooked rice (serving)", 1, "piece"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        #  total_calories NULL မဖြစ်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-9)")

    # =========================
    # I-10 Sheet-Pan Chicken Curry Dinner (1 serving)
    # =========================
    def create_i10_sheet_pan_chicken_curry_dinner_if_not_exists():
        title = "Sheet-Pan Chicken Curry Dinner / シートパンチキンカレーディナー"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Preheat oven to 425°F (220°C).\n"
            "2) Curry paste: mix oil, curry powder, tomato paste, honey, ginger, garlic, turmeric, salt, pepper, lime juice.\n"
            "3) Put chicken on a rimmed baking sheet.\n"
            "4) Toss sweet potato, broccoli, bell pepper, red onion, chickpeas with ~2/3 curry paste.\n"
            "5) Spread veggies around chicken. Rub remaining paste on chicken.\n"
            "6) Roast 20–25 min until chicken reaches 165°F/74°C and veggies are tender.\n"
            "7) Serve with cilantro, lime, yogurt (or coconut milk).\n\n"
            "JP:\n"
            "1) オーブンを220°Cに予熱する。\n"
            "2) カレーペースト: 油、カレー粉、トマトペースト、はちみつ、しょうが、にんにく、ターメリック、塩、こしょう、ライム汁を混ぜる。\n"
            "3) 天板（縁付き）に鶏肉を置く。\n"
            "4) さつまいも、ブロッコリー、パプリカ、赤玉ねぎ、ひよこ豆にペーストの2/3を絡める。\n"
            "5) 野菜を鶏肉の周りに広げ、残りのペーストを鶏肉に塗る。\n"
            "6) 20〜25分焼き、鶏肉の中心温度74°CになればOK。野菜も柔らかくする。\n"
            "7) 香菜、ライム、ヨーグルト（またはココナッツミルク）で提供。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="One-pan roasted chicken curry with veggies (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=40,   # prep + roast (approx)
                taste_profile="Curry-Savory",
                cuisine_type="Indian",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        #  always update fields (so instructions never stay NULL)
        recipe.description = "One-pan roasted chicken curry with veggies (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 40
        recipe.taste_profile = "Curry-Savory"
        recipe.cuisine_type = "Indian"
        recipe.is_child_friendly = True

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # original serves 3-4 -> use ~1/4 scale for 1 serving
        items = [
            # Curry paste
            ("olive oil", 0.75, "tbsp"),
            ("curry powder", 1.5, "tsp"),
            ("tomato paste", 0.75, "tsp"),
            ("honey", 0.75, "tsp"),
            ("ginger", 0.75, "tsp"),
            ("garlic", 1, "piece"),
            ("turmeric powder", 0.25, "tsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.125, "tsp"),
            ("lime juice", 1.0, "tsp"),

            # Sheet pan
            ("chicken thigh", 170, "g"),
            ("sweet potato", 0.25, "piece"),
            ("broccoli", 80, "g"),
            ("red bell pepper", 0.25, "piece"),
            ("red onion", 0.125, "piece"),
            ("chickpeas", 100, "g"),

            # Serving (optional but useful)
            ("cilantro", 0.5, "tbsp"),
            ("lime", 0.25, "piece"),
            ("yogurt", 0.125, "cup"),
            ("coconut milk", 0.125, "cup"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        #  prevent NULL
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated '{title}' (I-10)")

    #=======Beef================
    def upsert_recipe_base(title, description, instructions, cook_time_minutes,
                      taste_profile, cuisine_type, is_child_friendly):

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set NOT-NULL fields BEFORE flush
        recipe.description = description
        recipe.instructions = instructions or "EN:\nTBD\n\nJP:\n未記入"
        recipe.servings = 1
        recipe.cook_time_minutes = cook_time_minutes
        recipe.taste_profile = taste_profile
        recipe.cuisine_type = cuisine_type
        recipe.is_child_friendly = is_child_friendly

        #  flush AFTER fields are set (now INSERT won't have NULL instructions)
        db.session.flush()

        # reset ingredients (update-safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # prevent NULL calories (optional)
        if getattr(recipe, "total_calories", None) is None:
            recipe.total_calories = 0

        return recipe
    #----------------------------
    #牛肉とピーマンの細切り炒め
    #----------------------------
    def create_colorful_chinjao_rosu_if_not_exists():
        title = "Colorful Chinjao Rousi / 彩り青椒肉絲（牛肉とピーマンの細切り炒め）"

        instructions = (
            "EN:\n"
            "1. Season beef with soy sauce/sake/salt, rest 5 min, add oil and coat with starch.\n"
            "2. Slice peppers and bamboo shoots thin.\n"
            "3. Stir-fry beef, then add aromatics and vegetables.\n"
            "4. Season with soy sauce + oyster sauce + a pinch of sugar; finish with a little oil.\n\n"
            "JP:\n"
            "1. 牛肉に下味→5分→油を混ぜ、炒める直前に片栗粉をまぶす。\n"
            "2. ピーマン/パプリカ/たけのこを細切り。\n"
            "3. 牛肉→香味→野菜を強火で炒める。\n"
            "4. (B)で調味し、香りづけに少量の油を加える。"
        )

        recipe = upsert_recipe_base(
            title=title,
            description="Colorful beef & peppers stir-fry (1 serving)",
            instructions=instructions,
            cook_time_minutes=20,
            taste_profile="Savory",
            cuisine_type="Japanese",
            is_child_friendly=True
        )

        items = [
            ("beef", 40, "g"),
            ("katakuriko", 0.25, "tsp"),
            ("green pepper", 1, "piece"),
            ("red bell pepper", 0.25, "piece"),
            ("bamboo shoots", 15, "g"),
            ("scallions", 5, "g"),
            ("ginger", 0.5, "tsp"),
            ("oil", 0.375, "tbsp"),   # salad oil 3/4 tbsp -> /2
            ("oil", 0.25, "tsp"),     # sesame oil 1/2 tsp -> /2 (use oil key)
            # A (beef seasoning)
            ("soy sauce", 0.125, "tsp"),
            ("cooking sake", 0.166, "tsp"),
            ("salt", 0.10, "tsp"),
            ("oil", 0.125, "tsp"),
            # B (seasoning)
            ("soy sauce", 0.25, "tsp"),
            ("oyster sauce", 1, "tsp"),
            ("brown sugar", 0.25, "tsp"),
            ("salt", 0.083, "tsp"),
            ("black pepper", 0.10, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #------------------------------
    #Beef & Daikon Stir-fry
    #------------------------------
    def create_beef_daikon_stirfry_if_not_exists():
        title = "Beef & Daikon Stir-fry / 牛肉と大根の香り炒め"

        instructions = (
            "EN:\n"
            "1. Cut daikon into batons, tear mushrooms, cut beef.\n"
            "2. Stir-fry daikon, then add beef + mushrooms.\n"
            "3. Add soy sauce + mirin + oil, toss; top with scallions.\n\n"
            "JP:\n"
            "1. 大根は短冊、まいたけは小房、牛肉は一口大。\n"
            "2. 大根→牛肉→まいたけの順に炒める。\n"
            "3. (A)を加えて炒め合わせ、青ねぎを散らす。"
        )

        recipe = upsert_recipe_base(
            title=title,
            description="Savory beef & daikon stir-fry (1 serving)",
            instructions=instructions,
            cook_time_minutes=15,
            taste_profile="Savory",
            cuisine_type="Japanese",
            is_child_friendly=True
        )

        items = [
            ("daikon", 100, "g"),
            ("maitake mushroom", 25, "g"),
            ("beef", 75, "g"),
            ("oil", 0.25, "tbsp"),
            ("scallions", 3, "g"),
            # A
            ("soy sauce", 0.75, "tbsp"),
            ("mirin", 0.5, "tbsp"),
            ("oil", 0.25, "tbsp"),  # sesame oil -> use oil key
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Beef & Burdock Shigureni (1 serving)
    # =========================
    def create_beef_gobo_shigureni_if_not_exists():
        title = "Beef & Burdock Shigureni / 牛肉とたっぷりごぼうのしぐれ煮"

        instructions_text = (
            "EN:\n"
            "1) Julienne ginger. Shave burdock (sasagaki) and soak briefly in water.\n"
            "2) Bring sauce (soy sauce + mirin + sake + water) to a simmer.\n"
            "3) Add beef and burdock, simmer until liquid is almost gone.\n\n"
            "JP:\n"
            "1) しょうがはせん切り。ごぼうはささがきにして水にさっとさらす。\n"
            "2) (A)を鍋で煮立てる。\n"
            "3) 牛肉とごぼうを加え、汁気がなくなるまで煮詰める。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (so it never stays blank)
        recipe.description = "Sweet-salty beef & burdock simmer (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Sweet-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("ginger", 5, "g"),
            ("gobo (burdock)", 40, "g"),
            ("beef", 50, "g"),
            # A
            ("soy sauce", 0.666, "tbsp"),
            ("mirin", 0.666, "tbsp"),
            ("cooking sake", 0.5, "tbsp"),
            ("water", 0.25, "cup"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # prevent NULL calories
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    #--------------------------------------
    #Beef & Cabbage Black Pepper Stir-fry
    #--------------------------------------
    def create_beef_cabbage_blackpepper_if_not_exists():
        title = "Beef & Cabbage Black Pepper Stir-fry / 牛肉とキャベツのこしょう炒め"

        instructions = (
            "EN:\n"
            "1. Marinate beef with soy sauce + oil, then coat with starch.\n"
            "2. Sear beef briefly and set aside.\n"
            "3. Stir-fry cabbage + onion; add sauce and return beef.\n\n"
            "JP:\n"
            "1. 牛肉にしょうゆ+油→片栗粉をもみ込む。キャベツ/玉ねぎを切る。(A)混ぜる。\n"
            "2. 牛肉を焼いて取り出す。\n"
            "3. 野菜を焼く→(A)→牛肉を戻し、汁気を飛ばしながら絡める。"
        )

        recipe = upsert_recipe_base(
            title=title,
            description="Peppery beef & cabbage stir-fry (1 serving)",
            instructions=instructions,
            cook_time_minutes=15,
            taste_profile="Peppery-Sour",
            cuisine_type="Japanese",
            is_child_friendly=False
        )

        items = [
            ("beef", 100, "g"),
            ("soy sauce", 0.5, "tsp"),
            ("oil", 1.5, "tsp"),          # sesame oil 3 tsp -> /2
            ("katakuriko", 0.5, "tbsp"),
            ("cabbage", 125, "g"),
            ("onion", 50, "g"),           # 1/2 -> /2 (approx)
            # A
            ("soy sauce", 0.5, "tbsp"),
            ("vinegar", 0.5, "tbsp"),
            ("black pepper", 0.5, "tsp"),
            ("oil", 1.0, "tsp"),          # pan oil (3 tsp total used) -> approx /2
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #----------------------------------
    #Eggplant & Beef Stir-fry
    #----------------------------------
    def create_eggplant_beef_stirfry_if_not_exists():
        title = "Eggplant & Beef Stir-fry / なすと牛肉の炒め物"

        instructions = (
            "EN:\n"
            "1. Cut eggplant and score skin; slice beef; cut scallion.\n"
            "2. Pan-fry eggplant, wipe excess oil.\n"
            "3. Add sauce, then beef + scallion; toss quickly.\n\n"
            "JP:\n"
            "1. なすは切って切り目。牛肉/ねぎを切る。\n"
            "2. なすを焼く→余分な油を拭く。\n"
            "3. (A)→牛肉+ねぎを加え、炒め合わせる。"
        )

        recipe = upsert_recipe_base(
            title=title,
            description="Soy-scented eggplant & beef (1 serving)",
            instructions=instructions,
            cook_time_minutes=10,
            taste_profile="Sweet-Savory",
            cuisine_type="Japanese",
            is_child_friendly=True
        )

        items = [
            ("eggplant", 1, "piece"),
            ("beef", 50, "g"),
            ("scallions", 20, "g"),     # 1/2本 -> /2 (approx)
            ("oil", 1, "tbsp"),
            # A
            ("soy sauce", 1, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("cooking sake", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #----------------------------------
    #Beef & Tomato Soy Stir-fry
    #----------------------------------
    def create_beef_tomato_soysauce_if_not_exists():
        title = "Beef & Tomato Soy Stir-fry / 牛肉とトマトのしょうゆ炒め"

        instructions = (
            "EN:\n"
            "1. Cut beef and tomato; slice scallions.\n"
            "2. Stir-fry beef with oil; season salt/pepper.\n"
            "3. Add tomato quickly; add soy sauce + sake; top scallions.\n\n"
            "JP:\n"
            "1. 牛肉/トマト/青ねぎを切る。\n"
            "2. ごま油で牛肉→塩こしょう。\n"
            "3. トマト→(A)を強火で絡め、青ねぎ。"
        )

        recipe = upsert_recipe_base(
            title=title,
            description="Light beef & tomato soy stir-fry (1 serving)",
            instructions=instructions,
            cook_time_minutes=20,
            taste_profile="Light-Savory",
            cuisine_type="Japanese",
            is_child_friendly=True
        )

        items = [
            ("beef", 75, "g"),
            ("tomato", 0.5, "piece"),
            ("scallions", 1, "piece"),
            ("salt", 0.10, "tsp"),
            ("black pepper", 0.10, "tsp"),
            ("oil", 0.25, "tbsp"),     # sesame oil 1/2 tbsp -> /2
            # A
            ("soy sauce", 0.5, "tbsp"),
            ("cooking sake", 0.5, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #------------------------------------
    #Shungiku & Beef Butter Stir-fry
    #------------------------------------
    def create_shungiku_beef_butter_if_not_exists():
        title = "Shungiku & Beef Butter Stir-fry / 春菊と牛肉の炒め物"

        instructions = (
            "EN:\n"
            "1. Separate shungiku stems/leaves; slice onion.\n"
            "2. Toss beef with sake.\n"
            "3. Saute stems + onion with butter; add beef.\n"
            "4. Add leaves + mirin + remaining butter; finish soy sauce.\n\n"
            "JP:\n"
            "1. 春菊は軸と葉を分け、玉ねぎ薄切り。\n"
            "2. 牛肉に酒をからめる。\n"
            "3. バターで軸+玉ねぎ→牛肉。\n"
            "4. 葉+みりん+残りバター→しょうゆで仕上げ。"
        )

        recipe = upsert_recipe_base(
            title=title,
            description="Butter-flavored shungiku & beef (1 serving)",
            instructions=instructions,
            cook_time_minutes=20,
            taste_profile="Buttery-Savory",
            cuisine_type="Japanese",
            is_child_friendly=True
        )

        items = [
            ("shungiku (chrysanthemum greens)", 75, "g"),
            ("onion", 50, "g"),
            ("beef", 75, "g"),
            ("cooking sake", 0.5, "tbsp"),
            ("butter", 0.75, "tbsp"),
            ("mirin", 0.5, "tbsp"),
            ("soy sauce", 0.5, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #--------------------------------
    #Beef & Myshroom Bulgogi Style
    #--------------------------------
    def create_beef_mushroom_bulgogi_style_if_not_exists():
        title = "Beef & Mushroom Bulgogi Style / 牛肉とたっぷりきのこのプルコギ風"

        instructions = (
            "EN:\n"
            "1. Slice onion; prep mushrooms; slice beef.\n"
            "2. Stir-fry beef, then onion and mushrooms.\n"
            "3. Add soy sauce + garlic flavor sauce (or soy sauce + garlic powder) and toss.\n\n"
            "JP:\n"
            "1. 玉ねぎ/きのこを切る。牛肉を炒める。\n"
            "2. 玉ねぎ→きのこを加えて炒める。\n"
            "3. ステーキしょうゆ(にんにく風味)で炒め合わせる。"
        )

        recipe = upsert_recipe_base(
            title=title,
            description="Garlic-soy bulgogi-style beef with mushrooms (1 serving)",
            instructions=instructions,
            cook_time_minutes=10,
            taste_profile="Garlic-Soy",
            cuisine_type="Japanese",
            is_child_friendly=True
        )

        # original is 2–3 servings -> use factor 0.4 (≈ 2.5 servings)
        factor = 0.4

        items = [
            ("onion", 100 * factor, "g"),
            ("shimeji mushroom", 40 * factor, "g"),
            ("maitake mushroom", 50 * factor, "g"),
            ("king oyster mushroom", 1 * factor, "piece"),
            ("beef", 150 * factor, "g"),
            ("oil", 1 * factor, "tbsp"),
            # original sauce: steak soy sauce garlic flavor 4 tbsp
            ("soy sauce", 4 * factor, "tbsp"),
            ("garlic powder", 0.25, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Koku-uma Gyudon (1 serving)
    # =========================
    def create_kokuuma_gyudon_if_not_exists():
        title = "Koku-uma Gyudon / コクうま牛丼"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1. Slice onion into 5mm strips along the grain.\n"
            "2. Cut beef into bite-size pieces if large.\n"
            "3. Bring sauce (A) to a boil, add onion and simmer ~5 min.\n"
            "4. Add beef, skim foam, simmer ~5 min to absorb flavor.\n"
            "5. Serve over rice and top with pickled ginger if you like.\n\n"
            "JP:\n"
            "1. 玉ねぎは繊維にそって5mm厚さの薄切り。\n"
            "2. 牛肉は大きければ食べやすい大きさに切る。\n"
            "3. 鍋にタレ(A)を入れてひと煮立ち→玉ねぎを入れて約5分煮る。\n"
            "4. 牛肉を加えて火を通し、アクを取りながら約5分煮て味をなじませる。\n"
            "5. ご飯にのせ、好みで紅しょうがを添える。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Sweet-savory gyudon (1 serving / 一人前)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 20
            recipe.taste_profile = "Sweet-Savory"
            recipe.cuisine_type = "Japanese"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Sweet-savory gyudon (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Sweet-Savory",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()  # get recipe.id

        # ---- reset ingredients (safe update) ----
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: recipe.docx ထဲမှာ (A) sauce အသေးစိတ်စာရင်းက text အနေနဲ့မပါလာလို့
        # အခုက "basic gyudon sauce" အနေနဲ့ ထည့်ထားတယ် (နောက်မှ မင်း recipe အတိအကျနဲ့ ပြန်ညှိလို့ရ)
        items = [
            ("onion", 0.25, "piece"),              # 1/2 for 2 servings -> 1/4 for 1 serving
            ("beef (thin sliced)", 125, "g"),      # 250g for 2 servings -> 125g
            ("cooked rice (serving)", 1, "serving"),
            ("white rice", 180, "g"),

            # Sauce (A) - basic gyudon sauce
            ("water", 120, "ml"),
            ("soy sauce", 1.5, "tbsp"),
            ("mirin", 1.5, "tbsp"),
            ("sugar", 1.0, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (instructions OK)")

    # =========================
    # B-11 Nikudofu (Beef & Tofu Simmer) / 肉豆腐 (1 serving)
    # =========================
    def create_nikudofu_if_not_exists():
        title = "Nikudofu (Beef & Tofu Simmer) / 肉豆腐"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        #  instructions သည် DB မှာ NOT NULL ဖြစ်လို့
        #    "ရှိပြီးသား recipe" ကို update လုပ်တဲ့အချိန်မှာလည်း
        #    instructions ကို မဖြစ်မနေ ထည့်ပေးရပါတယ်။
        instructions_text = (
            "EN:\n"
            "1. Cut tofu into 4 pieces. Slice green onion diagonally (about 1cm).\n"
            "2. Heat (A) in a pot. When boiling, add beef and tofu and simmer.\n"
            "   When liquid reduces to about half, add green onion and simmer until cooked.\n"
            "3. Serve and top with onsen egg.\n\n"
            "JP:\n"
            "1. 豆腐は4等分に切り、ねぎは1cm幅の斜め切りにする。\n"
            "2. 鍋に（A）を入れて中火にかけ、煮立ったら牛肉と豆腐を入れて煮る。\n"
            "   煮汁が半分くらいになったらねぎを加えて火が通るまで煮る。\n"
            "3. 器に盛り、温泉卵をのせる。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Sweet-salty simmered beef & tofu (1 serving / 一人前)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 20  # docx shows 20 min
            recipe.taste_profile = "Savory-Sweet"
            recipe.cuisine_type = "Japanese"
            recipe.is_child_friendly = True
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Sweet-salty simmered beef & tofu (1 serving / 一人前)",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=20,   # docx shows 20 min
                taste_profile="Savory-Sweet",
                cuisine_type="Japanese",
                is_child_friendly=True
            )
            db.session.add(recipe)
            db.session.flush()

        #  ingredients အဟောင်းတွေ delete လုပ်ပြီး ပြန်ထည့် (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        #  docx snippet မှာ 材料(分量) မပါတာကြောင့်
        #    အောက်က quantity တွေက "အလေ့အထ" 1人前 estimate ပါ။
        #    နောက်မှ သင့် word/pdf အပြည့်အစုံအတိုင်း ပြန်ညှိနိုင်ပါတယ်။
        items = [
            ("firm tofu", 150, "g"),
            ("beef", 120, "g"),
            ("spring onion", 30, "g"),
            ("onsen egg", 1, "piece"),

            # (A) sauce (estimated)
            ("soy sauce", 1, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("sake", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("water", 150, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # kcal ကို calc_calories.py နဲ့တွက်ပြီး update လုပ်မယ်ဆို
        # အခုချိန် 0 ပေးထားရင် NULL မဖြစ်တော့ပါ (နောက်မှ script နဲ့ overwrite ဖြစ်မယ်)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated recipe '{title}' (B-11) with instructions (NOT NULL safe)")

    # =========================
    # Beef & Broccoli Chinese Stir-fry (1 serving)
    # 元: 牛ブロッコリー中華炒主菜 (2～3人分) -> ここでは2人分として1/2にスケール
    # =========================
    def create_beef_broccoli_chinese_stirfry_if_not_exists():
        title = "Beef & Broccoli Chinese Stir-fry / 牛ブロッコリー中華炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1. Mix the sauce ingredients in a small bowl.\n"
            "2. Put beef + marinade (soy sauce, sake, broccoli) in a bag, massage well.\n"
            "3. Add cornstarch, massage again to coat.\n"
            "4. Heat sesame oil in a pan, stir-fry beef. When color changes, add broccoli and sauce, stir-fry about 1 minute.\n\n"
            "JP:\n"
            "1. 器にタレ（◎）を入れて混ぜておく。\n"
            "2. ビニール袋に牛肉と下味（△）を入れて揉み込む。\n"
            "3. 片栗粉を入れてさらに揉み込む。\n"
            "4. フライパンにごま油を熱し、牛肉を炒め、色が変わったらブロッコリーとタレを入れて約1分炒めて完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            #  IMPORTANT: existing でも instructions を必ず入れる (NULL対策)
            recipe.description = "Chinese-style beef & broccoli stir-fry (1 serving / 一人前)"
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 15
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Chinese"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Chinese-style beef & broccoli stir-fry (1 serving / 一人前)",
                instructions=instructions_text,   # ✅ NOT NULL column -> must set
                servings=1,
                cook_time_minutes=15,
                taste_profile="Savory",
                cuisine_type="Chinese",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # ---- Ingredients reset (update safe) ----
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # 元(2～3人分)の材料: 牛こま190g, 醤油3g, 酒小匙1, 片栗粉3g, ごま油小匙1～, ボイルブロ120g,
        # タレ: コチュ5g, 甜麺10g, オイスター10g, にんにくチューブ1.5cm, 酒小匙
        # → ここでは「2人分」として 1/2 にした
        items = [
            ("beef (komagire) / 牛こま肉", 95, "g"),
            ("soy sauce / 醤油", 1.5, "g"),
            ("sake / 料理酒", 2.5, "ml"),
            ("cornstarch / 片栗粉", 1.5, "g"),
            ("sesame oil / ごま油", 2.5, "ml"),
            ("broccoli (boiled) / ボイルブロッコリー", 60, "g"),

            ("gochujang / コチュジャン", 2.5, "g"),
            ("tenmenjiang / 甜麺醤", 5, "g"),
            ("oyster sauce / オイスターソース", 5, "g"),
            ("garlic (paste) / にんにく", 0.5, "g"),
            ("sake / 料理酒 (sauce)", 2.5, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # total_calories は calc_calories.py で後から計算される想定なら触らない
        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Beef + Green Pepper + Carrot + Onion Chinese Stir-fry (1 serving)
    # 牛肉とピーマン、人参、玉ねぎの中華炒め
    # =========================
    def create_beef_pepper_carrot_onion_chinese_stirfry_if_not_exists():
        title = "Beef Pepper Carrot Onion Stir-fry / 牛肉とピーマン・人参・玉ねぎの中華炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Slice onion and carrot thin. Cut green pepper into strips.\n"
            "2) Slice beef thin. Mix beef with soy sauce + cornstarch (and a little oil), rest 5 min.\n"
            "3) Heat oil. Stir-fry beef quickly, remove once.\n"
            "4) Stir-fry onion + carrot, then add green pepper.\n"
            "5) Return beef, add sauce (soy sauce + oyster sauce + sugar + water), toss 30–60 sec.\n"
            "6) Finish with sesame oil.\n\n"
            "JP:\n"
            "1) 玉ねぎ・人参を薄切り、ピーマンは細切りにする。\n"
            "2) 牛肉に下味（しょうゆ＋片栗粉＋少量の油）を揉み込み、5分置く。\n"
            "3) 油で牛肉をサッと炒めて一度取り出す。\n"
            "4) 玉ねぎ→人参→ピーマンの順に炒める。\n"
            "5) 牛肉を戻し、タレ（しょうゆ＋オイスター＋砂糖＋水）を入れて30〜60秒炒め合わせる。\n"
            "6) 仕上げにごま油。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions blank/NULL 防止)
        recipe.description = "Chinese-style beef & veggie stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Chinese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※量は1人前の目安。後であなたの分量に合わせて調整OK。
        items = [
            ("beef", 120, "g"),
            ("green pepper", 1, "piece"),
            ("carrot", 40, "g"),
            ("onion", 0.25, "piece"),

            # beef marinade
            ("soy sauce", 0.5, "tbsp"),
            ("cornstarch", 1.0, "tsp"),
            ("oil", 0.5, "tsp"),

            # stir-fry oil
            ("oil", 1.0, "tbsp"),

            # sauce
            ("soy sauce", 1.0, "tbsp"),
            ("oyster sauce", 1.0, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("water", 2.0, "tbsp"),

            # finish
            ("sesame oil", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # keep non-NULL (calc_calories.py will overwrite later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Beef + Green Pepper + Carrot + Onion Chinese Stir-fry (1 serving)
    # 牛肉とピーマン、人参、玉ねぎの中華炒め
    # =========================
    def create_beef_pepper_carrot_onion_chinese_stirfry_if_not_exists():
        title = "Beef Pepper Carrot Onion Stir-fry / 牛肉とピーマン・人参・玉ねぎの中華炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Slice onion and carrot thin. Cut green pepper into strips.\n"
            "2) Slice beef thin. Mix beef with soy sauce + cornstarch (and a little oil), rest 5 min.\n"
            "3) Heat oil. Stir-fry beef quickly, remove once.\n"
            "4) Stir-fry onion + carrot, then add green pepper.\n"
            "5) Return beef, add sauce (soy sauce + oyster sauce + sugar + water), toss 30–60 sec.\n"
            "6) Finish with sesame oil.\n\n"
            "JP:\n"
            "1) 玉ねぎ・人参を薄切り、ピーマンは細切りにする。\n"
            "2) 牛肉に下味（しょうゆ＋片栗粉＋少量の油）を揉み込み、5分置く。\n"
            "3) 油で牛肉をサッと炒めて一度取り出す。\n"
            "4) 玉ねぎ→人参→ピーマンの順に炒める。\n"
            "5) 牛肉を戻し、タレ（しょうゆ＋オイスター＋砂糖＋水）を入れて30〜60秒炒め合わせる。\n"
            "6) 仕上げにごま油。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions blank/NULL 防止)
        recipe.description = "Chinese-style beef & veggie stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Chinese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # ※量は1人前の目安。後であなたの分量に合わせて調整OK。
        items = [
            ("beef", 120, "g"),
            ("green pepper", 1, "piece"),
            ("carrot", 40, "g"),
            ("onion", 0.25, "piece"),

            # beef marinade
            ("soy sauce", 0.5, "tbsp"),
            ("cornstarch", 1.0, "tsp"),
            ("oil", 0.5, "tsp"),

            # stir-fry oil
            ("oil", 1.0, "tbsp"),

            # sauce
            ("soy sauce", 1.0, "tbsp"),
            ("oyster sauce", 1.0, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("water", 2.0, "tbsp"),

            # finish
            ("sesame oil", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # keep non-NULL (calc_calories.py will overwrite later)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # (3) Chinese Miso Stir-fry with Akame-imo (1 serving)
    # 中華味噌赤目芋炒め
    # =========================
    def create_chinese_miso_akameimo_stirfry_if_not_exists():
        title = "Chinese Miso Akame-imo Stir-fry / 中華味噌赤目芋炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Peel and cut akame-imo (taro/yam) into bite-size pieces.\n"
            "2) Boil or microwave until just tender.\n"
            "3) Mix sauce: miso + soy sauce + sugar + sake + water (or chicken stock).\n"
            "4) Heat oil, stir-fry the akame-imo, then add sauce and coat well.\n"
            "5) Finish with sesame oil and sesame seeds (optional).\n\n"
            "JP:\n"
            "1) 赤目芋を皮むきして食べやすい大きさに切る。\n"
            "2) 下ゆで（またはレンジ）して軽く火を通す。\n"
            "3) タレ：味噌＋しょうゆ＋砂糖＋酒＋水（or 鶏ガラ）を混ぜる。\n"
            "4) 油で芋を炒め、タレを加えて全体に絡める。\n"
            "5) 仕上げにごま油。好みで白ごま。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Chinese-style miso stir-fry with akame-imo (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Sweet"
        recipe.cuisine_type = "Chinese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("akame-imo (taro/yam)", 180, "g"),
            ("oil", 1.0, "tbsp"),

            # sauce
            ("miso", 1.0, "tbsp"),
            ("soy sauce", 1.0, "tsp"),
            ("sugar", 1.0, "tsp"),
            ("sake", 1.0, "tbsp"),
            ("water", 2.0, "tbsp"),

            # finish (optional)
            ("sesame oil", 0.5, "tsp"),
            ("sesame seeds", 1.0, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Indo-Chinese Beef Sizzling (1 serving)
    # インド中華のビーフシズリング
    # =========================
    def create_indo_chinese_beef_sizzling_if_not_exists():
        title = "Indo-Chinese Beef Sizzling / インド中華のビーフシズリング"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Slice beef thin. Marinate with soy sauce + cornstarch + ginger/garlic.\n"
            "2) Mix sauce: soy sauce + vinegar + ketchup + sugar + water.\n"
            "3) Stir-fry beef quickly, remove.\n"
            "4) Stir-fry onion + bell pepper, return beef.\n"
            "5) Pour sauce, thicken with cornstarch slurry, finish with chili oil (optional).\n\n"
            "JP:\n"
            "1) 牛肉は薄切り。しょうゆ＋片栗粉＋にんにく/しょうがで下味。\n"
            "2) タレ：しょうゆ＋酢＋ケチャップ＋砂糖＋水を混ぜる。\n"
            "3) 牛肉を手早く炒めて一度取り出す。\n"
            "4) 玉ねぎ・ピーマンを炒め、牛肉を戻す。\n"
            "5) タレを加えてとろみ付け（片栗粉水）、好みでラー油。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Spicy Indo-Chinese style sizzling beef (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Spicy-Savory"
        recipe.cuisine_type = "Indo-Chinese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("beef", 150, "g"),
            ("onion", 0.25, "piece"),
            ("bell pepper", 0.5, "piece"),
            ("oil", 1.0, "tbsp"),

            # marinade
            ("soy sauce", 0.5, "tbsp"),
            ("cornstarch", 1.0, "tsp"),
            ("garlic", 1.0, "tsp"),
            ("ginger", 1.0, "tsp"),

            # sauce
            ("soy sauce", 1.0, "tbsp"),
            ("vinegar", 1.0, "tsp"),
            ("ketchup", 1.0, "tbsp"),
            ("sugar", 1.0, "tsp"),
            ("water", 3.0, "tbsp"),

            # thickener
            ("cornstarch", 1.0, "tsp"),
            ("water", 2.0, "tbsp"),

            # optional
            ("chili oil", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Chinese-style Beef Shabu Salad (1 serving)
    # 中華風♡レタスとわかめの牛しゃぶサラダ
    # =========================
    def create_chinese_beef_shabu_lettuce_wakame_salad_if_not_exists():
        title = "Chinese Beef Shabu Salad / 中華風♡レタスとわかめの牛しゃぶサラダ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Boil water, quickly shabu-shabu the beef, then cool and drain.\n"
            "2) Wash lettuce and tear into bite-size pieces.\n"
            "3) Rehydrate wakame (if dried) and drain well.\n"
            "4) Mix dressing: soy sauce + vinegar + sesame oil + sugar + garlic (optional).\n"
            "5) Plate lettuce + wakame + beef, pour dressing, top with sesame seeds.\n\n"
            "JP:\n"
            "1) 沸騰したお湯で牛肉をさっとしゃぶしゃぶし、冷まして水気を切る。\n"
            "2) レタスは洗って手でちぎる。\n"
            "3) わかめは戻して水気を切る（乾燥の場合）。\n"
            "4) ドレッシング：しょうゆ＋酢＋ごま油＋砂糖＋にんにく（任意）を混ぜる。\n"
            "5) レタス＋わかめ＋牛肉を盛り、ドレッシングをかけ、白ごまを散らす。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Refreshing Chinese-style beef shabu salad (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Fresh-Savory"
        recipe.cuisine_type = "Japanese-Chinese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("lettuce", 80, "g"),
            ("wakame", 3, "g"),                 # dried; if fresh, change to 30g
            ("beef (thin sliced)", 120, "g"),

            # dressing
            ("soy sauce", 1.0, "tbsp"),
            ("vinegar", 1.0, "tsp"),
            ("sesame oil", 1.0, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("garlic", 0.5, "tsp"),             # optional
            ("sesame seeds", 1.0, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Chinese-style Beef Steak (1 serving)
    # 中華ビフテキ
    # =========================
    def create_chinese_bifuteki_if_not_exists():
        title = "Chinese Beef Steak / 中華ビフテキ"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions_text = (
            "EN:\n"
            "1) Pat beef dry, season with salt & pepper.\n"
            "2) Mix sauce: soy sauce + oyster sauce + sugar + water (or stock).\n"
            "3) Sear beef in hot oil until desired doneness, rest.\n"
            "4) In the same pan, sauté garlic, add sauce, simmer briefly.\n"
            "5) Slice beef, pour sauce, finish with sesame oil and scallions.\n\n"
            "JP:\n"
            "1) 牛肉の水気を拭き、塩こしょう。\n"
            "2) タレ：しょうゆ＋オイスター＋砂糖＋水（or スープ）を混ぜる。\n"
            "3) 熱した油で牛肉を焼き、好みの焼き加減で取り出して休ませる。\n"
            "4) 同じフライパンでにんにくを炒め、タレを入れて軽く煮詰める。\n"
            "5) 牛肉を切って盛り、タレをかけ、ごま油・ねぎで仕上げ。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Chinese-style beef steak with savory sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Chinese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("beef steak", 180, "g"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("oil", 1.0, "tbsp"),
            ("garlic", 1.0, "tsp"),
            ("scallions", 5, "g"),

            # sauce
            ("soy sauce", 1.0, "tbsp"),
            ("oyster sauce", 1.0, "tbsp"),
            ("sugar", 0.5, "tsp"),
            ("water", 2.0, "tbsp"),
            ("sesame oil", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Korean Beef
    # =========================
    # Korean Beef Stir-fry (Bulgogi style) / 韓国風牛肉の炒め物（プルコギ風）
    # 1 serving (converted from 2 servings)
    # =========================
    def create_korean_beef_bulgogi_stirfry_if_not_exists():
        title = "Korean Beef Stir-fry (Bulgogi style) / 韓国風牛肉の炒め物（プルコギ風）"

        # NOTE from source: cook time 10 min, excluding marinating time :contentReference[oaicite:3]{index=3}
        instructions_text = (
            "EN:\n"
            "1. Put beef in a bowl. Add seasoning (soy sauce, sake, grated garlic, grated ginger, chili, sesame oil, chopped scallion) and mix well. Rest ~20 min.\n"
            "2. Prep vegetables: separate shimeji, slice onion, cut nira.\n"
            "3. Add shimeji + onion into the beef and mix.\n"
            "4. Stir-fry everything over medium-high heat (no extra oil needed). When cooked, add nira quickly. Serve and sprinkle sesame seeds.\n\n"
            "JP:\n"
            "1. ボウルに牛肉を入れ、下味（しょうゆ・酒・にんにく・しょうが・一味・ごま油・ねぎ）を順に加えて混ぜ、約20分おく。\n"
            "2. しめじはほぐす。たまねぎは1cm幅に切る。にらは3〜4cmに切る。\n"
            "3. 牛肉にしめじとたまねぎを加えて混ぜ、さらに味をなじませる。\n"
            "4. フライパンで中火〜強めの中火で炒め、火が通ったらにらをサッと混ぜる。器に盛り、白ごまをふる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            #  IMPORTANT: update branch မှာလည်း instructions ကို "အမြဲ" ထည့်ပေးရမယ် (မဟုတ်ရင် DB မှာ NULL/အဟောင်း ဖြစ်နေမယ်)
            recipe.description = "Korean bulgogi-style beef stir-fry (1 serving). Cook time excludes marinating."
            recipe.instructions = instructions_text
            recipe.servings = 1
            recipe.cook_time_minutes = 10
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Korean"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Korean bulgogi-style beef stir-fry (1 serving). Cook time excludes marinating.",
                instructions=instructions_text,
                servings=1,
                cook_time_minutes=10,
                taste_profile="Savory",
                cuisine_type="Korean",
                is_child_friendly=False,
            )
            db.session.add(recipe)
            db.session.flush()

        #  safe update: delete old ingredients then insert new ones
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # From source: (2 servings) -> convert to (1 serving) by half :contentReference[oaicite:4]{index=4}
        items_1_serving = [
            ("beef", 100, "g"),
            ("soy sauce", 1, "tbsp"),
            ("sake", 0.5, "tbsp"),
            ("garlic", 1/6, "tsp"),
            ("ginger", 0.25, "tsp"),
            ("ichimi togarashi", 0.125, "tsp"),
            ("sesame oil", 0.5, "tbsp"),
            ("scallion", 2.5, "cm"),
            ("shimeji mushrooms", 50, "g"),
            ("onion", 75, "g"),
            ("nira", 25, "g"),
            ("sesame seeds", 1, "pinch"),
        ]

        for name, qty, unit in items_1_serving:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # kcal from source: 390 kcal per serving :contentReference[oaicite:5]{index=5}
        # (later you can overwrite by calc script)
        recipe.total_calories = 390

        db.session.commit()
        print(f"Created/Updated '{title}' (1 serving) with total_calories=390")

    # =========================
    # Korean-style Nikujaga / 韓国風肉じゃが (1 serving)
    # (converted from 2 servings -> half)
    # =========================
    def create_korean_nikujaga_if_not_exists():
        title = "Korean-style Nikujaga / 韓国風肉じゃが"

        instructions_text = (
            "EN:\n"
            "1) Stir-fry beef in sesame oil.\n"
            "2) Add potato, carrot, onion. Add water and boil.\n"
            "3) Add seasonings (soy sauce, sake, mirin, gochujang/tobanjan, ginger, sugar).\n"
            "4) Cover with foil/otoshibuta and simmer about 10 minutes.\n"
            "5) When mostly cooked, add beans and zha cai, finish.\n\n"
            "JP:\n"
            "1) 牛肉をごま油で炒める。\n"
            "2) 具材（じゃがいも・にんじん・玉ねぎ）を入れ、水を加えて茹でる。\n"
            "3) 調味料（醤油・酒・みりん・豆板醤・生姜・砂糖）を入れる。\n"
            "4) アルミホイルや落とし蓋で約10分煮込む。\n"
            "5) ある程度煮えたら豆とザーサイを入れて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  IMPORTANT: instructions NULL 防止 (exists/update branch မှာလည်း必ず入れる)
        recipe.description = "Korean-style spicy nikujaga (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Savory-Spicy"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # update safe: reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # NOTE: ingredient.name ကို kcal 計算အတွက် "English key only" သုံးထားပါတယ်
        # 原文(2人分): potato 3, carrot 1, onion 1/2, beef 200g, zha cai, chili 1,
        # soy 2tbsp, sake 2tbsp, mirin 2tbsp, tobanjan 1tsp, ginger 1tsp, sugar 1tbsp
        # + step3 mentions beans -> add beans here (estimate)
        items = [
            ("potato", 1.5, "piece"),
            ("carrot", 0.5, "piece"),
            ("onion", 0.25, "piece"),
            ("beef", 100, "g"),
            ("zha cai", 15, "g"),
            ("dried chili pepper", 0.5, "piece"),

            ("soy sauce", 1, "tbsp"),
            ("sake", 1, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("tobanjan", 0.5, "tsp"),
            ("ginger", 0.5, "tsp"),
            ("sugar", 0.5, "tbsp"),

            ("sesame oil", 0.5, "tbsp"),
            ("water", 250, "ml"),

            ("beans", 50, "g"),  # “豆” quantity not listed -> reasonable default
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # NULL မဖြစ်စေချင်လို့ (calc_calories.py နဲ့နောက်မှ overwrite လုပ်လို့ရ)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean Bulgogi Stir-fry / 韓国風プルコギ炒め (1 serving)
    # =========================
    def create_korean_bulgogi_stirfry_if_not_exists():
        title = "Korean Bulgogi Stir-fry / 韓国風プルコギ炒め"

        instructions_text = (
            "EN:\n"
            "1) Slice beef thin. Mix bulgogi sauce (soy sauce, sugar, garlic, ginger, sesame oil, sesame seeds).\n"
            "2) Marinate beef 15–20 min.\n"
            "3) Stir-fry onion and carrot, then add beef.\n"
            "4) When beef is cooked, add green onion and finish.\n\n"
            "JP:\n"
            "1) 牛肉を薄切りにし、プルコギだれ（しょうゆ・砂糖・にんにく・しょうが・ごま油・白ごま）を混ぜる。\n"
            "2) 牛肉を15〜20分ほど漬け込む。\n"
            "3) 玉ねぎ・にんじんを炒め、牛肉を加える。\n"
            "4) 火が通ったら青ねぎを加えて仕上げる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Korean-style bulgogi stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Sweet"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 150, "g"),
            ("onion", 0.25, "piece"),
            ("carrot", 40, "g"),
            ("green onion", 15, "g"),
            ("oil", 0.5, "tbsp"),

            # bulgogi sauce
            ("soy sauce", 1.0, "tbsp"),
            ("sugar", 1.0, "tsp"),
            ("garlic", 1.0, "tsp"),
            ("ginger", 0.5, "tsp"),
            ("sesame oil", 1.0, "tsp"),
            ("sesame seeds", 1.0, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean spicy beef & tofu summer veggie stir-fry (1 serving)
    # 韓国風・牛肉と豆腐のピリ辛夏野菜炒め
    # =========================
    def create_korean_spicy_beef_tofu_summerveggie_stirfry_if_not_exists():
        title = "Korean Spicy Beef & Tofu Summer Veggie Stir-fry / 韓国風・牛肉と豆腐のピリ辛夏野菜炒め"

        instructions_text = (
            "EN:\n"
            "1) Cut tofu into cubes. Cut summer veggies (eggplant, zucchini, bell pepper) into bite-size pieces.\n"
            "2) Mix sauce: gochujang + soy sauce + garlic + sugar + sesame oil + water.\n"
            "3) Stir-fry beef first, remove.\n"
            "4) Stir-fry veggies, then add tofu gently.\n"
            "5) Return beef, add sauce, toss 1–2 minutes. Finish with sesame seeds.\n\n"
            "JP:\n"
            "1) 豆腐は角切り、夏野菜（なす・ズッキーニ・ピーマン等）も食べやすく切る。\n"
            "2) タレ：コチュジャン＋しょうゆ＋にんにく＋砂糖＋ごま油＋水を混ぜる。\n"
            "3) 先に牛肉を炒めて一度取り出す。\n"
            "4) 野菜を炒め、豆腐を崩さないように加える。\n"
            "5) 牛肉を戻しタレを絡めて1〜2分炒め、白ごまで仕上げ。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Korean-style spicy beef & tofu with summer vegetables (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Spicy-Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 120, "g"),
            ("firm tofu", 150, "g"),
            ("eggplant", 120, "g"),
            ("zucchini", 80, "g"),
            ("bell pepper", 0.5, "piece"),
            ("onion", 0.25, "piece"),
            ("oil", 1.0, "tbsp"),

            # sauce
            ("gochujang", 1.0, "tbsp"),
            ("soy sauce", 1.0, "tbsp"),
            ("garlic", 1.0, "tsp"),
            ("sugar", 1.0, "tsp"),
            ("sesame oil", 1.0, "tsp"),
            ("water", 2.0, "tbsp"),
            ("sesame seeds", 1.0, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean spicy simmered beef & Kaga thick cucumber (1 serving)
    # 旨辛！加賀太きゅうりと牛肉の韓国風煮込み
    # =========================
    def create_korean_spicy_kaga_cucumber_beef_stew_if_not_exists():
        title = "Spicy Kaga Cucumber & Beef Korean Simmer / 旨辛！加賀太きゅうりと牛肉の韓国風煮込み"

        instructions_text = (
            "EN:\n"
            "1) Peel thick cucumber (if needed), remove seeds, cut into chunks.\n"
            "2) Slice beef. Sauté garlic in oil, then brown beef.\n"
            "3) Add cucumber and simmering liquid (water/stock + soy sauce + gochujang + sugar).\n"
            "4) Simmer until cucumber is tender. Adjust saltiness/spice.\n"
            "5) Finish with sesame oil and scallions.\n\n"
            "JP:\n"
            "1) 加賀太きゅうりは皮・種を取り、食べやすく切る。\n"
            "2) 牛肉を切り、油でにんにくを炒めてから牛肉を炒める。\n"
            "3) きゅうりと煮汁（水/だし＋しょうゆ＋コチュジャン＋砂糖）を入れる。\n"
            "4) きゅうりが柔らかくなるまで煮込む。\n"
            "5) 仕上げにごま油・ねぎ。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Umami-spicy Korean-style simmered beef with Kaga thick cucumber (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Umami-Spicy"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 150, "g"),
            ("kaga thick cucumber", 250, "g"),
            ("garlic", 1.0, "tsp"),
            ("oil", 1.0, "tbsp"),

            # simmer sauce
            ("soy sauce", 1.0, "tbsp"),
            ("gochujang", 1.0, "tbsp"),
            ("sugar", 1.0, "tsp"),
            ("water", 250, "ml"),

            # finish
            ("sesame oil", 1.0, "tsp"),
            ("scallions", 10, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Mild Japchae (Korean Glass Noodles) / 辛くない韓国料理 チャプチェ (1 serving)
    # =========================
    def create_mild_korean_japchae_if_not_exists():
        title = "Mild Japchae / 辛くない韓国料理 チャプチェ"

        instructions_text = (
            "EN:\n"
            "1) Soak/cook glass noodles until tender, rinse and drain.\n"
            "2) Slice beef and vegetables (carrot, onion, bell pepper, spinach/mushrooms).\n"
            "3) Stir-fry beef with a little soy sauce.\n"
            "4) Stir-fry vegetables separately, lightly season.\n"
            "5) Mix sauce: soy sauce + sugar + sesame oil + garlic.\n"
            "6) Combine noodles + beef + veggies, add sauce and toss. Finish with sesame seeds.\n\n"
            "JP:\n"
            "1) 春雨（韓国春雨）を戻して茹で、冷まして水気を切る。\n"
            "2) 牛肉と野菜（にんじん・玉ねぎ・ピーマン・ほうれん草/きのこ）を細切り。\n"
            "3) 牛肉を炒め、少量のしょうゆで下味。\n"
            "4) 野菜は別々に炒めて軽く味付け。\n"
            "5) タレ：しょうゆ＋砂糖＋ごま油＋にんにく。\n"
            "6) 春雨・牛肉・野菜を合わせ、タレを絡め、白ごまで仕上げ。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Non-spicy Korean japchae (glass noodles) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory-Sweet"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("sweet potato noodles (dangmyeon)", 70, "g"),  # dry weight
            ("beef", 80, "g"),
            ("carrot", 40, "g"),
            ("onion", 0.25, "piece"),
            ("bell pepper", 0.5, "piece"),
            ("spinach", 60, "g"),
            ("mushroom", 50, "g"),
            ("oil", 1.0, "tsp"),

            # sauce
            ("soy sauce", 1.0, "tbsp"),
            ("sugar", 1.0, "tsp"),
            ("sesame oil", 1.0, "tsp"),
            ("garlic", 1.0, "tsp"),
            ("sesame seeds", 1.0, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean-style Beef & Zenmai Stir-fry with Bean Sprouts (1 serving)
    # 韓国風・牛肉ゼンマイ炒め豆もやし添え
    # =========================
    def create_korean_beef_zenmai_stirfry_with_sprouts_if_not_exists():
        title = "Korean Beef & Zenmai Stir-fry / 韓国風・牛肉ゼンマイ炒め豆もやし添え"

        instructions_text = (
            "EN:\n"
            "1) Rinse and drain zenmai (fernbrake). If salted, soak/desalt first.\n"
            "2) Blanch bean sprouts briefly and drain.\n"
            "3) Slice beef thin. Mix sauce: soy sauce + garlic + sugar + sesame oil.\n"
            "4) Stir-fry beef, then add zenmai. Add sauce and stir well.\n"
            "5) Serve with bean sprouts on the side; top with sesame seeds and green onion.\n\n"
            "JP:\n"
            "1) ゼンマイは洗って水気を切る（塩漬けの場合は塩抜き）。\n"
            "2) 豆もやしはサッと茹でて水気を切る。\n"
            "3) 牛肉を薄切りにし、タレ（しょうゆ・にんにく・砂糖・ごま油）を混ぜる。\n"
            "4) 牛肉を炒め、ゼンマイを加えて炒め合わせ、タレを絡める。\n"
            "5) 豆もやしを添え、白ごま・ねぎで仕上げる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Korean-style beef & zenmai stir-fry with bean sprouts (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 120, "g"),
            ("zenmai (fernbrake)", 120, "g"),
            ("mung bean sprouts", 120, "g"),
            ("oil", 1.0, "tsp"),

            # sauce
            ("soy sauce", 1.0, "tbsp"),
            ("garlic", 1.0, "tsp"),
            ("sugar", 1.0, "tsp"),
            ("sesame oil", 1.0, "tsp"),

            # finish
            ("sesame seeds", 1.0, "tsp"),
            ("green onion", 10, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean Beef Chijimi (Korean Pancake) / 韓国風牛肉のチヂミ (1 serving)
    # =========================
    def create_korean_beef_chijimi_if_not_exists():
        title = "Korean Beef Chijimi / 韓国風牛肉のチヂミ"

        instructions_text = (
            "EN:\n"
            "1) Mix batter: flour + starch + water + egg + salt.\n"
            "2) Add sliced beef and vegetables (green onion, carrot, onion).\n"
            "3) Heat oil in pan, pour batter thinly.\n"
            "4) Cook until crispy, flip and cook other side.\n"
            "5) Serve with dipping sauce (soy sauce + vinegar + sesame oil).\n\n"
            "JP:\n"
            "1) 生地（小麦粉＋片栗粉＋水＋卵＋塩）を混ぜる。\n"
            "2) 牛肉と野菜（ねぎ・にんじん・玉ねぎ等）を加える。\n"
            "3) フライパンに油を熱し、薄く流し入れる。\n"
            "4) カリッと焼き、裏返して両面焼く。\n"
            "5) タレ（しょうゆ＋酢＋ごま油）で食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Korean-style beef chijimi (pancake) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 80, "g"),
            ("green onion", 20, "g"),
            ("carrot", 30, "g"),
            ("onion", 0.25, "piece"),

            # batter
            ("flour", 0.33, "cup"),
            ("cornstarch", 1.0, "tbsp"),
            ("egg", 1.0, "piece"),
            ("water", 0.33, "cup"),
            ("salt", 0.25, "tsp"),

            # frying
            ("oil", 1.0, "tbsp"),

            # dipping sauce
            ("soy sauce", 1.0, "tbsp"),
            ("vinegar", 1.0, "tsp"),
            ("sesame oil", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean Soy-braised Beef / 牛肉の醤油煮（韓国料理） (1 serving)
    # =========================
    def create_korean_soy_braised_beef_if_not_exists():
        title = "Korean Soy-braised Beef / 牛肉の醤油煮（韓国料理）"

        instructions_text = (
            "EN:\n"
            "1) Cut beef into bite-size pieces.\n"
            "2) In a pot, add soy sauce, sugar, sake (or mirin), garlic, ginger, and water/stock.\n"
            "3) Add beef and bring to a simmer. Skim foam.\n"
            "4) Add onion (and optional carrot). Simmer until tender.\n"
            "5) Finish with sesame oil and green onion; serve.\n\n"
            "JP:\n"
            "1) 牛肉を食べやすく切る。\n"
            "2) 鍋にしょうゆ・砂糖・酒（またはみりん）・にんにく・しょうが・水（だし）を入れる。\n"
            "3) 牛肉を入れて煮立て、アクを取る。\n"
            "4) 玉ねぎ（好みでにんじん）を加え、柔らかくなるまで煮る。\n"
            "5) 仕上げにごま油とねぎ。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Korean-style soy-braised beef (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 35
        recipe.taste_profile = "Savory-Sweet"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 180, "g"),
            ("onion", 0.5, "piece"),
            ("carrot", 0.25, "piece"),  # optional

            # braising liquid
            ("soy sauce", 2.0, "tbsp"),
            ("sugar", 1.0, "tbsp"),
            ("sake", 1.0, "tbsp"),
            ("garlic", 1.0, "tsp"),
            ("ginger", 1.0, "tsp"),
            ("water", 250, "ml"),

            # finish
            ("sesame oil", 1.0, "tsp"),
            ("green onion", 10, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean Beef Dumplings (Mandu) / 牛肉たっぷり☆韓国餃子 (1 serving)
    # =========================
    def create_korean_beef_mandu_if_not_exists():
        title = "Korean Beef Dumplings (Mandu) / 牛肉たっぷり☆韓国餃子"

        instructions_text = (
            "EN:\n"
            "1) Mix filling: ground beef + tofu (squeezed) + cabbage (salted & drained) + green onion + garlic.\n"
            "2) Season with soy sauce, sesame oil, salt & pepper.\n"
            "3) Wrap filling in dumpling wrappers.\n"
            "4) Pan-fry with a little oil, add water, cover and steam until cooked.\n"
            "5) Serve with dipping sauce (soy sauce + vinegar + sesame oil).\n\n"
            "JP:\n"
            "1) 具（牛ひき肉・水切り豆腐・塩もみキャベツ・ねぎ・にんにく）を混ぜる。\n"
            "2) しょうゆ・ごま油・塩こしょうで味付け。\n"
            "3) 皮で包む。\n"
            "4) フライパンで焼き、水を入れて蓋をして蒸し焼きにする。\n"
            "5) タレ（しょうゆ＋酢＋ごま油）で食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  ALWAYS set (instructions NULL 防止)
        recipe.description = "Beef-loaded Korean dumplings (mandu) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 30
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("ground beef", 120, "g"),
            ("firm tofu", 80, "g"),
            ("cabbage", 120, "g"),
            ("green onion", 10, "g"),
            ("garlic", 1.0, "tsp"),

            # seasoning
            ("soy sauce", 1.0, "tbsp"),
            ("sesame oil", 1.0, "tsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),

            # wrappers (about 8 pieces)
            ("dumpling wrappers", 8, "piece"),

            # cooking
            ("oil", 1.0, "tsp"),
            ("water", 60, "ml"),

            # dipping sauce
            ("soy sauce", 1.0, "tbsp"),
            ("vinegar", 1.0, "tsp"),
            ("sesame oil", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Beef(Thai Style)
    # =========================
    # Thai Beef Tomato Nira Egg Stir-fry / タイ風・牛トマにら玉炒め (1 serving)
    # (converted from 2-3 servings -> approx 1/2.5)
    # =========================
    def create_thai_beef_tomato_nira_egg_stirfry_if_not_exists():
        title = "Thai Beef Tomato Nira Egg Stir-fry / タイ風・牛トマにら玉炒め"

        instructions_text = (
            "EN:\n"
            "1) Cut nira into 5cm pieces, dice tomato, beat eggs. Mix beef with A seasonings.\n"
            "2) Fry eggs in oil, keep half-soft, remove.\n"
            "3) Wipe pan, stir-fry beef. When color changes, add tomato.\n"
            "4) When tomato softens, add nira + mixed seasoning sauce; simmer/stir 2–3 min to thicken.\n"
            "5) Return eggs, mix once, serve.\n\n"
            "JP:\n"
            "1) にらは5cm、トマトは角切り、卵は溶く。牛肉にAをもみ込む。合わせ調味料を混ぜる。\n"
            "2) 油で卵を半熟に炒めて取り出す。\n"
            "3) 牛肉を炒め、色が変わったらトマトを加える。\n"
            "4) トマトが崩れてきたら、にらと合わせ調味料を加え2〜3分炒め煮。\n"
            "5) 卵を戻してひと混ぜして完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  instructions NULL 防止
        recipe.description = "Thai-style beef, tomato, nira and egg stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, scaled from 2-3 servings ~ divide by 2.5) ----
        # Original: beef 200g, eggs 2-3, nira 50g, tomato 200g
        # A: fish sauce 1 tsp, sake 1 tsp, sugar 1 tsp, katakuriko 2 tsp
        # Sauce: fish sauce 1 tbsp, sake 1 tbsp, sugar 1 tsp
        scale = 1 / 2.5

        items = [
            ("beef", round(200 * scale, 1), "g"),                 # ~80g
            ("egg", round(2.5 * scale, 2), "piece"),              # ~1.0 egg
            ("nira", round(50 * scale, 1), "g"),                  # ~20g
            ("tomato", round(200 * scale, 1), "g"),               # ~80g
            ("oil", 1.0, "tsp"),

            # A seasonings (per beef)
            ("fish sauce", round(1 * scale, 2), "tsp"),
            ("sake", round(1 * scale, 2), "tsp"),
            ("sugar", round(1 * scale, 2), "tsp"),
            ("katakuriko", round(2 * scale, 2), "tsp"),

            # mixed seasoning sauce
            ("fish sauce", round(3 * scale, 2), "tsp"),           # 1 tbsp = 3 tsp
            ("sake", round(3 * scale, 2), "tsp"),
            ("sugar", round(1 * scale, 2), "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0  # later calc_calories.py will overwrite

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Thai Beef Padang Curry / タイ風 牛肉のパダンカレー (1 serving)
    # =========================
    def create_thai_beef_padang_curry_if_not_exists():
        title = "Thai Beef Padang Curry / タイ風 牛肉のパダンカレー"

        instructions_text = (
            "EN:\n"
            "1) Heat sesame oil and lightly fry red curry paste.\n"
            "2) Add about 2/3 of coconut milk and simmer.\n"
            "3) Add beef and onion, then add fish sauce, sugar, and remaining coconut milk.\n"
            "4) Simmer until thickened.\n\n"
            "JP:\n"
            "1) フライパンにごま油を敷き、レッドカレーペーストを軽く炒める。\n"
            "2) ココナッツミルクの一部を加えて煮る。\n"
            "3) 牛肉・玉ねぎ・ナンプラー・砂糖・残りのココナッツミルクを加える。\n"
            "4) よく煮詰めてとろみが出たら完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  instructions NULL 防止
        recipe.description = "Thai-style beef padang curry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Spicy-Creamy"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving; roughly half of the doc amounts) ----
        # Original doc: red curry paste 50g, sesame oil 1 tbsp, coconut milk 350ml,
        # beef 300g, fish sauce 1 tsp, sugar 1 tsp, onion 1/2.
        # We convert to 1 serving by /2 (typical for these quantities).
        items = [
            ("red curry paste", 25, "g"),
            ("sesame oil", 0.5, "tbsp"),
            ("coconut milk", 175, "ml"),
            ("beef", 150, "g"),
            ("fish sauce", 0.5, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("onion", 0.25, "piece"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0  # later calc_calories.py will overwrite

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Thai Spicy & Refreshing Beef Salad / タイ風さっぱりピリ辛《牛肉サラダ》 (1 serving)
    # =========================
    def create_thai_spicy_beef_salad_if_not_exists():
        title = "Thai Spicy & Refreshing Beef Salad / タイ風さっぱりピリ辛《牛肉サラダ》"

        instructions_text = (
            "EN:\n"
            "1) Tenderize beef, season with salt & pepper, add sake + soy sauce, marinate ~10 min.\n"
            "2) Heat a little oil, sauté garlic, then grill beef slowly on low heat. Slice.\n"
            "3) Slice onion thin and soak in water; tear coriander.\n"
            "4) Mix dressing (lemon juice, soy sauce, sugar, oyster sauce, chili).\n"
            "5) Toss onion + coriander + beef with dressing.\n\n"
            "JP:\n"
            "1) 牛肉を叩き、塩こしょう＋酒＋しょうゆで下味をつけ10分ほど寝かせる。\n"
            "2) 油でにんにくを炒め、牛肉を弱火でじっくり焼き、食べやすく切る。\n"
            "3) 玉ねぎは薄切りにして水にさらす。パクチーはちぎる。\n"
            "4) ドレッシング（レモン汁・しょうゆ・砂糖・オイスター・唐辛子）を混ぜる。\n"
            "5) 玉ねぎ・パクチー・牛肉をドレッシングでよく和える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  instructions NULL 防止
        recipe.description = "Refreshing spicy Thai-style beef salad (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Spicy-Sour"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving; from doc amounts) ----
        items = [
            ("beef steak", 150, "g"),          # ステーキ用牛肉150g
            ("onion", 0.25, "piece"),          # 玉ねぎ1/4個
            ("coriander", 50, "g"),            # パクチー50g
            ("garlic", 1, "clove"),            # にんにく1かけ

            # beef seasoning
            ("salt", 0.25, "tsp"),             # 塩 少々
            ("black pepper", 0.25, "tsp"),     # こしょう 少々
            ("sake", 1, "tbsp"),               # 酒 大さじ1
            ("soy sauce", 1, "tbsp"),          # しょうゆ 大さじ1

            # dressing
            ("lemon juice", 2, "tbsp"),        # レモン汁 大さじ2
            ("soy sauce", 1, "tbsp"),          # しょうゆ 大さじ1
            ("sugar", 0.5, "tbsp"),            # 砂糖 大さじ1/2
            ("oyster sauce", 1, "tsp"),        # オイスターソース 小さじ1
            ("red chili", 0.5, "piece"),       # 赤とうがらし 1/2本

            # cooking
            ("oil", 1, "tsp"),                 # フライパン用の油（適量 → 目安）
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0  # later calc_calories.py will overwrite

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Thai Beef & Komatsuna Oyster Stir-fry (1 serving)
    # タイ風牛肉と小松菜のオイスターソース炒め
    # =========================
    def create_thai_beef_komatsuna_oyster_if_not_exists():
        title = "Thai Beef & Komatsuna Oyster Stir-fry / タイ風牛肉と小松菜のオイスターソース炒め"

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        instructions = (
            "EN:\n"
            "1. Marinate beef with oyster sauce, light soy sauce (siu kao) and starch.\n"
            "2. Cut komatsuna into 4–5 cm pieces. Mince garlic and chili (optional).\n"
            "3. Mix the sauce ingredients.\n"
            "4. Stir-fry beef with garlic/chili.\n"
            "5. Add komatsuna stems first, then leaves.\n"
            "6. Pour sauce and stir-fry quickly over high heat.\n\n"
            "JP:\n"
            "1. 牛肉にオイスターソース、シーウカオ、片栗粉を揉み込む。\n"
            "2. 小松菜は4〜5cmに切り、にんにく・生唐辛子（好み）をみじん切り。\n"
            "3. タレ材料を混ぜておく。\n"
            "4. フライパンで油を熱し、牛肉＋にんにく＋唐辛子を炒める。\n"
            "5. 7割火が通ったら小松菜の茎→葉の順に入れる。\n"
            "6. タレを回しかけ、強火で一気に炒めて完成。"
        )

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
            recipe.description = "Thai-style stir-fried beef and komatsuna with oyster sauce (1 serving)"
            recipe.instructions = instructions
            recipe.servings = 1
            recipe.cook_time_minutes = 20
            recipe.taste_profile = "Savory"
            recipe.cuisine_type = "Thai"
            recipe.is_child_friendly = False
        else:
            recipe = Recipe(
                user_id=user.id,
                title=title,
                description="Thai-style stir-fried beef and komatsuna with oyster sauce (1 serving)",
                instructions=instructions,
                servings=1,
                cook_time_minutes=20,
                taste_profile="Savory",
                cuisine_type="Thai",
                is_child_friendly=False
            )
            db.session.add(recipe)
            db.session.flush()

        # reset ingredients (safe update)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Word steps mention: oyster sauce / siu kao / katakuriko + komatsuna + garlic + chili + sauce :contentReference[oaicite:1]{index=1}
        items = [
            ("beef", 200, "g"),
            ("komatsuna", 200, "g"),
            ("garlic", 1, "clove"),
            ("thai chili", 1, "piece"),      # optional

            # marinade
            ("oyster sauce", 1, "tbsp"),
            ("light soy sauce", 1, "tsp"),   # シーウカオ想定
            ("katakuriko", 1, "tsp"),

            # sauce (typical; Word doesn't list exact amounts)
            ("oyster sauce", 1, "tbsp"),
            ("light soy sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),
            ("water", 2, "tbsp"),

            ("oil", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(
                    recipe_id=recipe.id,
                    name=name,
                    quantity=qty,
                    unit=unit
                )
            )

        # kcal は後で計算して入れる運用なら、ここでは NULL のままでもOK
        # でも「NULLがイヤ」なら一旦0を入れておいて、後で一括計算で上書きでもOK
        # recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Thai Beef & Eggplant Stir-fry / 牛肉となすのタイ風炒め (1 serving)
    # =========================
    def create_thai_beef_eggplant_stirfry_if_not_exists():
        title = "Thai Beef & Eggplant Stir-fry / 牛肉となすのタイ風炒め"

        instructions_text = (
            "EN:\n"
            "1) Cut eggplant into bite-size pieces. Slice onion and mince garlic.\n"
            "2) Mix sauce: oyster sauce + soy sauce + fish sauce + sugar + water.\n"
            "3) Stir-fry garlic and beef, then add eggplant.\n"
            "4) Add sauce and cook until eggplant is tender.\n"
            "5) Finish with basil/chili if you like.\n\n"
            "JP:\n"
            "1) なすは食べやすく切り、玉ねぎは薄切り、にんにくはみじん切り。\n"
            "2) タレ（オイスター・しょうゆ・ナンプラー・砂糖・水）を混ぜる。\n"
            "3) にんにくと牛肉を炒め、なすを加える。\n"
            "4) タレを加えて、なすが柔らかくなるまで炒め煮。\n"
            "5) お好みでバジルや唐辛子で仕上げ。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Thai-style stir-fried beef and eggplant (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 180, "g"),
            ("eggplant", 200, "g"),
            ("onion", 0.25, "piece"),
            ("garlic", 1, "clove"),
            ("oil", 1, "tbsp"),

            # sauce
            ("oyster sauce", 1, "tbsp"),
            ("soy sauce", 1, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),
            ("water", 2, "tbsp"),

            # optional
            ("thai basil", 10, "g"),
            ("thai chili", 1, "piece"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Thai Shiso Beef Rolls / タイ風大葉の牛肉まき (1 serving)
    # =========================
    def create_thai_shiso_beef_rolls_if_not_exists():
        title = "Thai Shiso Beef Rolls / タイ風大葉の牛肉まき"

        instructions_text = (
            "EN:\n"
            "1) Place shiso leaves on beef slices and roll tightly.\n"
            "2) Mix sauce: fish sauce + soy sauce + sugar + lime/lemon juice.\n"
            "3) Pan-fry rolls with a little oil until cooked.\n"
            "4) Pour sauce and lightly glaze.\n\n"
            "JP:\n"
            "1) 牛薄切りに大葉をのせて巻く。\n"
            "2) タレ（ナンプラー＋しょうゆ＋砂糖＋ライム/レモン汁）を混ぜる。\n"
            "3) 少量の油で巻きを焼き、火を通す。\n"
            "4) タレを入れて軽く照りをつける。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Thai-style beef rolls with shiso leaves (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Sour"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("beef", 180, "g"),
            ("shiso leaves", 8, "piece"),
            ("oil", 1, "tsp"),

            # sauce
            ("fish sauce", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),
            ("lime juice", 1, "tbsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Thai Dry Curry / タイ風ドライカレー (1 serving)
    # =========================
    def create_thai_dry_curry_if_not_exists():
        title = "Thai Dry Curry / タイ風ドライカレー"

        instructions_text = (
            "EN:\n"
            "1) Chop onion and mince garlic.\n"
            "2) Stir-fry garlic and onion in oil.\n"
            "3) Add ground meat and cook.\n"
            "4) Add curry powder + fish sauce + soy sauce + sugar.\n"
            "5) Add vegetables if you like and stir-fry until dry.\n"
            "6) Serve with rice; top with fried egg if desired.\n\n"
            "JP:\n"
            "1) 玉ねぎをみじん切り、にんにくも刻む。\n"
            "2) 油でにんにく・玉ねぎを炒める。\n"
            "3) ひき肉を入れて炒める。\n"
            "4) カレー粉＋ナンプラー＋しょうゆ＋砂糖で味付け。\n"
            "5) 好みで野菜を加え、水分が飛ぶまで炒める。\n"
            "6) ご飯にのせ、目玉焼きをのせても良い。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Thai-style dry curry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Spicy-Savory"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal calculation အတွက် ingredient.name ကို English key only သုံး
        items = [
            ("ground beef", 120, "g"),     # or ground chicken/pork
            ("onion", 0.5, "piece"),
            ("garlic", 1, "clove"),
            ("oil", 1, "tsp"),

            ("curry powder", 1, "tbsp"),
            ("fish sauce", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),

            ("tomato", 80, "g"),          # optional veggie
            ("bell pepper", 0.5, "piece"),# optional veggie

            ("cooked rice (serving)", 1, "serving"),  # serving-based key (if you already use it)
            ("egg", 1, "piece"),           # optional topping
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Ethnic Steak & Glass Noodle Salad / 牛ステーキ肉と春雨のエスニックサラダ (1 serving)
    # =========================
    def create_ethnic_beef_steak_glassnoodle_salad_if_not_exists():
        title = "Ethnic Steak & Glass Noodle Salad / 牛ステーキ肉と春雨のエスニックサラダ"

        instructions_text = (
            "EN:\n"
            "1) Cook glass noodles, rinse and drain.\n"
            "2) Season steak with salt & pepper, pan-sear and rest; slice thin.\n"
            "3) Slice vegetables and herbs (onion, cucumber, coriander/mint).\n"
            "4) Mix dressing: fish sauce + lime/lemon juice + sugar + soy sauce + chili.\n"
            "5) Toss noodles + veggies + herbs with dressing, top with sliced steak.\n\n"
            "JP:\n"
            "1) 春雨を茹でて冷まし、水気を切る。\n"
            "2) ステーキ肉に塩こしょうし、焼いて休ませてから薄切り。\n"
            "3) 野菜・香草（玉ねぎ・きゅうり・パクチー/ミント等）を切る。\n"
            "4) ドレッシング（ナンプラー＋ライム/レモン汁＋砂糖＋しょうゆ＋唐辛子）を混ぜる。\n"
            "5) 春雨・野菜・香草を和え、牛肉をのせる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Ethnic salad with steak and glass noodles (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Sour-Savory"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("beef steak", 150, "g"),
            ("glass noodles", 50, "g"),      # dry

            ("onion", 0.25, "piece"),
            ("cucumber", 0.5, "piece"),
            ("coriander", 20, "g"),
            ("mint", 10, "g"),

            # dressing
            ("fish sauce", 2, "tsp"),
            ("lime juice", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("thai chili", 1, "piece"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Yam Nua (Thai Beef Salad) / ヤムアヌ タイビーフサラダ (1 serving)
    # =========================
    def create_yam_nua_thai_beef_salad_if_not_exists():
        title = "Yam Nua Thai Beef Salad / ヤムアヌ タイビーフサラダ"

        instructions_text = (
            "EN:\n"
            "1) Season steak with salt & pepper, grill/pan-sear to medium, rest and slice.\n"
            "2) Slice onion and tomato; chop herbs (coriander, mint).\n"
            "3) Mix dressing: fish sauce + lime juice + sugar + chili.\n"
            "4) Toss vegetables and herbs with dressing, then add sliced beef.\n\n"
            "JP:\n"
            "1) 牛ステーキ肉に塩こしょうし、焼いて休ませ、薄切りにする。\n"
            "2) 玉ねぎ・トマトを切り、パクチーやミントを刻む。\n"
            "3) ドレッシング（ナンプラー＋ライム汁＋砂糖＋唐辛子）を混ぜる。\n"
            "4) 野菜と香草を和え、牛肉を加えて混ぜる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Classic Thai beef salad (Yam Nua) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Sour-Spicy"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        #  kcal လွဲမသွားအောင် "beef steak" or "beef" key သုံး
        items = [
            ("beef steak", 180, "g"),
            ("onion", 0.25, "piece"),
            ("tomato", 120, "g"),
            ("cucumber", 0.5, "piece"),
            ("coriander", 20, "g"),
            ("mint", 10, "g"),

            # dressing
            ("fish sauce", 2, "tsp"),
            ("lime juice", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("thai chili", 1, "piece"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Thai Beef Basil Stir-fry Rice (Beef Gaprao) / タイ風牛肉のバジル炒めご飯 (1 serving)
    # =========================
    def create_thai_beef_basil_stirfry_rice_if_not_exists():
        title = "Thai Beef Basil Stir-fry Rice / タイ風牛肉のバジル炒めご飯"

        instructions_text = (
            "EN:\n"
            "1) Mince garlic and chili. Slice onion/bell pepper if using.\n"
            "2) Heat oil, stir-fry garlic and chili.\n"
            "3) Add beef and cook.\n"
            "4) Add sauce (oyster sauce + fish sauce + soy sauce + sugar).\n"
            "5) Add basil and quickly toss.\n"
            "6) Serve over rice; top with fried egg if desired.\n\n"
            "JP:\n"
            "1) にんにく・唐辛子を刻む（好みで玉ねぎ/ピーマン）。\n"
            "2) 油でにんにくと唐辛子を炒める。\n"
            "3) 牛肉を入れて炒める。\n"
            "4) タレ（オイスター＋ナンプラー＋しょうゆ＋砂糖）で味付け。\n"
            "5) バジルを入れてさっと炒め合わせる。\n"
            "6) ご飯にのせ、目玉焼きをのせてもOK。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Thai-style beef basil stir-fry over rice (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Spicy"
        recipe.cuisine_type = "Thai"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal က လွဲမသွားအောင် key သာမာန် names သုံး
        items = [
            ("beef", 180, "g"),
            ("thai basil", 15, "g"),
            ("garlic", 1, "clove"),
            ("thai chili", 1, "piece"),
            ("oil", 1, "tsp"),

            # sauce
            ("oyster sauce", 1, "tbsp"),
            ("fish sauce", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),

            # serve
            ("cooked rice (serving)", 1, "serving"),
            ("egg", 1, "piece"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Burmese Braised Beef Curry (Amè Hnat) / ビルマ風 牛肉煮込みカレー（アメーナッ） (1 serving)
    # =========================
    def create_ame_hnat_burmese_braised_beef_curry_if_not_exists():
        title = "Burmese Braised Beef Curry (Amè Hnat) / ビルマ風 牛肉煮込みカレー（アメーナッ）"

        instructions_text = (
            "EN:\n"
            "1) Cut beef into bite-sized cubes.\n"
            "2) Blend onion + tomato + garlic + ginger + green chili into a paste (add a little water if needed).\n"
            "3) Heat oil in a pot and brown the beef for about 8–10 minutes.\n"
            "4) Add the paste and stir-fry until fragrant.\n"
            "5) Add turmeric/paprika/coriander, mix well.\n"
            "6) Add water, cover and simmer on low heat 90–120 minutes until beef is tender.\n"
            "7) Season with salt and adjust taste. Serve with rice.\n\n"
            "JP:\n"
            "1) 牛肉を一口大に切る。\n"
            "2) 玉ねぎ＋トマト＋にんにく＋しょうが＋青唐辛子をペースト状にする（必要なら少量の水）。\n"
            "3) 鍋に油を熱し、牛肉を8〜10分ほど炒めて焼き色をつける。\n"
            "4) ペーストを加えて香りが立つまで炒める。\n"
            "5) ターメリック／パプリカ／コリアンダー粉を加えて混ぜる。\n"
            "6) 水を加えてフタをし、弱火で90〜120分煮込んで柔らかくする。\n"
            "7) 塩で味を整え、ご飯と一緒に盛る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（NOT NULL constraint safe）
        recipe.description = "Burmese-style braised beef curry (Amè Hnat) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 150   # simmer included (estimate)
        recipe.taste_profile = "Rich-Spicy"
        recipe.cuisine_type = "Burmese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal အတွက် key ကို normal English သုံး (nutrition_master နဲ့ match လုပ်လို့ရအောင်)
        items = [
            ("beef", 200, "g"),
            ("oil", 1.5, "tbsp"),
            ("onion", 0.5, "piece"),
            ("tomato", 1, "piece"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),
            ("green chili", 1, "piece"),

            ("turmeric", 0.25, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("ground coriander", 0.75, "tsp"),
            ("salt", 0.25, "tsp"),

            ("water", 300, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        #  total_calories NULL မကျန်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Burmese Beef Curry with Potatoes / ビルマ風 牛肉とじゃがいものカレー (1 serving)
    # =========================
    def create_burmese_beef_curry_with_potatoes_if_not_exists():
        title = "Burmese Beef Curry with Potatoes / ビルマ風 牛肉とじゃがいものカレー"

        instructions_text = (
            "EN:\n"
            "1) Cut beef into bite-size cubes. Cut potatoes into chunks.\n"
            "2) Blend onion + tomato + garlic + ginger into a paste (add a little water if needed).\n"
            "3) Heat oil in a pot. Brown the beef for 6–10 minutes.\n"
            "4) Add the paste and stir-fry until fragrant.\n"
            "5) Add spices (turmeric + paprika + ground coriander). Mix well.\n"
            "6) Add water and simmer 45–60 minutes.\n"
            "7) Add potatoes and simmer 20–30 minutes until tender.\n"
            "8) Season with salt. Serve with rice.\n\n"
            "JP:\n"
            "1) 牛肉を一口大に切り、じゃがいもも食べやすい大きさに切る。\n"
            "2) 玉ねぎ＋トマト＋にんにく＋しょうがをペースト状にする（必要なら少量の水）。\n"
            "3) 鍋に油を熱し、牛肉を6〜10分ほど炒めて焼き色をつける。\n"
            "4) ペーストを加えて香りが立つまで炒める。\n"
            "5) スパイス（ターメリック＋パプリカ＋コリアンダー粉）を加えて混ぜる。\n"
            "6) 水を加えて45〜60分煮込む。\n"
            "7) じゃがいもを加え、柔らかくなるまで20〜30分煮込む。\n"
            "8) 塩で味を整え、ご飯と一緒に盛る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（NOT NULL constraint safe）
        recipe.description = "Burmese-style beef curry with potatoes (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 110  # total estimate
        recipe.taste_profile = "Rich-Spicy"
        recipe.cuisine_type = "Burmese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal auto-calc 用に key は normalized English を推奨
        items = [
            ("beef", 180, "g"),
            ("potato", 150, "g"),
            ("oil", 1.5, "tbsp"),
            ("onion", 0.5, "piece"),
            ("tomato", 1, "piece"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),
            ("turmeric", 0.25, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("ground coriander", 0.75, "tsp"),
            ("salt", 0.25, "tsp"),
            ("water", 350, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        #  total_calories NULL မကျန်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Burmese Beef Noodles (Mont Di) / ビルマ風 牛肉ヌードル（モンディ） (1 serving)
    # =========================
    def create_burmese_beef_noodles_mont_di_if_not_exists():
        title = "Burmese Beef Noodles (Mont Di) / ビルマ風 牛肉ヌードル（モンディ）"

        instructions_text = (
            "EN:\n"
            "1) Slice beef thinly. Mince garlic and ginger. Slice scallions.\n"
            "2) In a pot, heat a little oil and stir-fry garlic + ginger until fragrant.\n"
            "3) Add beef and cook until browned.\n"
            "4) Add beef broth (or water + beef base). Season with soy sauce/fish sauce.\n"
            "5) Simmer 10–15 minutes. Adjust salt/pepper.\n"
            "6) Cook noodles separately. Blanch green vegetables.\n"
            "7) Assemble bowl: noodles + vegetables + beef soup.\n"
            "8) Top with scallions and chili oil if desired.\n\n"
            "JP:\n"
            "1) 牛肉を薄切りにし、にんにく・しょうがをみじん切り、ねぎを切る。\n"
            "2) 鍋に少量の油を熱し、にんにく＋しょうがを香りが出るまで炒める。\n"
            "3) 牛肉を加えて炒め、色が変わるまで火を通す。\n"
            "4) 牛だし（または水＋ビーフベース）を入れ、しょうゆ/ナンプラーで味付け。\n"
            "5) 10〜15分煮て、塩・こしょうで整える。\n"
            "6) 麺を別鍋でゆで、青菜もさっと湯通しする。\n"
            "7) 丼に麺＋青菜＋スープと牛肉を盛る。\n"
            "8) ねぎをのせ、好みでラー油をかける。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（NOT NULL constraint safe）
        recipe.description = "Burmese-style beef noodle soup (Mont Di) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 30
        recipe.taste_profile = "Savory-Spicy"
        recipe.cuisine_type = "Burmese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # nutrition_master に合わせて normalized key 推奨
        items = [
            ("noodles", 120, "g"),
            ("beef", 150, "g"),
            ("oil", 1, "tsp"),
            ("garlic", 2, "clove"),
            ("ginger", 8, "g"),
            ("scallions", 15, "g"),
            ("green vegetables", 80, "g"),

            # soup base
            ("beef base", 1, "tsp"),
            ("water", 400, "ml"),

            # seasoning
            ("soy sauce", 1, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("salt", 0.2, "tsp"),
            ("pepper", 0.2, "tsp"),

            # optional topping
            ("chili oil", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        #  total_calories NULL မကျန်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Aromatic Burmese Coconut Beef Curry / 香り高いビルマ風ココナッツ牛カレー (1 serving)
    # =========================
    def create_aromatic_burmese_coconut_beef_curry_if_not_exists():
        title = "Aromatic Burmese Coconut Beef Curry / 香り高いビルマ風ココナッツ牛カレー"

        instructions_text = (
            "EN:\n"
            "1) Cut beef into bite-sized cubes.\n"
            "2) Blend onion + garlic + ginger into a paste.\n"
            "3) Heat oil in a pot and brown the beef.\n"
            "4) Add the paste and stir-fry until fragrant.\n"
            "5) Add spices (turmeric + paprika + ground coriander). Mix well.\n"
            "6) Add coconut milk and water. Simmer 60–90 minutes until tender.\n"
            "7) Season with fish sauce/soy sauce and salt. Add lime at the end if desired.\n"
            "8) Serve with rice.\n\n"
            "JP:\n"
            "1) 牛肉を一口大に切る。\n"
            "2) 玉ねぎ＋にんにく＋しょうがをペースト状にする。\n"
            "3) 鍋に油を熱し、牛肉を炒めて焼き色をつける。\n"
            "4) ペーストを加えて香りが立つまで炒める。\n"
            "5) スパイス（ターメリック＋パプリカ＋コリアンダー粉）を加えて混ぜる。\n"
            "6) ココナッツミルク＋水を加え、弱火で60〜90分煮込む。\n"
            "7) ナンプラー/しょうゆと塩で味を整える（好みで最後にライム）。\n"
            "8) ご飯と一緒に盛る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Aromatic Burmese coconut beef curry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 120
        recipe.taste_profile = "Rich-Aromatic"
        recipe.cuisine_type = "Burmese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal auto-calc 用に normalized key 推奨
        items = [
            ("beef", 180, "g"),
            ("oil", 1.5, "tbsp"),
            ("onion", 0.5, "piece"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),

            ("coconut milk", 200, "ml"),
            ("water", 150, "ml"),

            ("turmeric", 0.25, "tsp"),
            ("paprika", 0.5, "tsp"),
            ("ground coriander", 0.75, "tsp"),

            ("fish sauce", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("salt", 0.2, "tsp"),

            # optional finish
            ("lime juice", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Burmese Beef Fry / ビルマ風 牛肉炒め (1 serving)
    # =========================
    def create_burmese_beef_fry_if_not_exists():
        title = "Burmese Beef Fry / ビルマ風 牛肉炒め"

        instructions_text = (
            "EN:\n"
            "1) Slice beef thinly. Mince garlic and ginger.\n"
            "2) Heat oil in a pan. Stir-fry garlic + ginger until fragrant.\n"
            "3) Add beef and stir-fry until cooked.\n"
            "4) Add onion and chili; stir-fry until onion softens.\n"
            "5) Season with soy sauce/fish sauce, salt and pepper.\n"
            "6) Finish with lime juice (optional). Serve with rice.\n\n"
            "JP:\n"
            "1) 牛肉を薄切りにし、にんにく・しょうがをみじん切りにする。\n"
            "2) フライパンに油を熱し、にんにく＋しょうがを香りが出るまで炒める。\n"
            "3) 牛肉を加えて炒め、火を通す。\n"
            "4) 玉ねぎと唐辛子を入れて、玉ねぎがしんなりするまで炒める。\n"
            "5) しょうゆ/ナンプラー、塩こしょうで味付け。\n"
            "6)（好みで）最後にライム汁を加え、ご飯と一緒に盛る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Burmese-style beef stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory-Spicy"
        recipe.cuisine_type = "Burmese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal auto-calc 用に normalized key 推奨
        items = [
            ("beef", 180, "g"),
            ("oil", 1, "tbsp"),
            ("garlic", 2, "clove"),
            ("ginger", 8, "g"),
            ("onion", 0.5, "piece"),
            ("green chili", 1, "piece"),

            ("soy sauce", 1, "tsp"),
            ("fish sauce", 1, "tsp"),
            ("salt", 0.2, "tsp"),
            ("pepper", 0.2, "tsp"),

            # optional finish
            ("lime juice", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 999

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Saba
    # =========================
    # Refreshing Fried Salted Mackerel / 塩さばのさっぱり揚げ (1 serving)
    # =========================
    def create_refreshing_fried_salted_mackerel_if_not_exists():
        title = "Refreshing Fried Salted Mackerel / 塩さばのさっぱり揚げ"

        instructions_text = (
            "EN:\n"
            "1) Cut salted mackerel into bite-size pieces. Add (A) and mix lightly; rest ~5 minutes.\n"
            "2) Drain moisture, coat with potato starch. Heat oil in a pan over medium heat and shallow-fry until cooked.\n"
            "3) Wipe excess oil, add (B) and quickly toss to coat. Sprinkle toasted sesame.\n\n"
            "JP:\n"
            "1) 塩さばをひと口大に切り、(A)を加えて軽く混ぜ、5分ほどおく。\n"
            "2) 水気をきって片栗粉をまぶし、中火の油で揚げ焼きして火を通す。\n"
            "3) 余分な油をふき取り、(B)を加えてさっと絡め、白ごまをふる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # ---- NULL防止 (必ず埋める) ----
        recipe.description = "Refreshing fried salted mackerel with sweet-sour glaze (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15   # doc: 15分 :contentReference[oaicite:1]{index=1}
        recipe.taste_profile = "Savory-Sweet-Sour"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # doc is 2人分, so /2
        items = [
            ("salted mackerel", 120, "g"),       # 塩さば 1尾分 -> 1/2尾分 :contentReference[oaicite:2]{index=2}
            ("katakuriko", 1.5, "tbsp"),            # 片栗粉 大さじ3 -> 1.5 :contentReference[oaicite:3]{index=3}
            ("oil", 1.0, "tbsp"),                   # サラダ油 大さじ2 -> 1 :contentReference[oaicite:4]{index=4}
            ("sesame seeds", 0.25, "tbsp"),         # いりごま 大さじ1/2 -> 1/4 :contentReference[oaicite:5]{index=5}

            # (A)
            ("sake", 0.5, "tbsp"),                  # 酒 大さじ1 -> 1/2 :contentReference[oaicite:6]{index=6}
            ("mirin", 0.5, "tbsp"),                 # みりん 大さじ1 -> 1/2 :contentReference[oaicite:7]{index=7}
            ("ginger (grated)", 0.25, "tbsp"),      # おろししょうが 大さじ1/2 -> 1/4 :contentReference[oaicite:8]{index=8}

            # (B)
            ("mirin", 1.0, "tbsp"),                 # みりん 大さじ2 -> 1 :contentReference[oaicite:9]{index=9}
            ("vinegar", 0.5, "tbsp"),               # 酢 大さじ1 -> 1/2 :contentReference[oaicite:10]{index=10}
            ("soy sauce", 0.5, "tsp"),              # しょうゆ 小さじ1 -> 1/2 :contentReference[oaicite:11]{index=11}
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal はあなたの仕組みで後で計算する想定 -> NULL回避だけ
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Easy Non-fried Salted Mackerel Nanban-zuke / 揚げないから簡単！塩さばの南蛮漬け (1 serving)
    # =========================
    def create_saba_nanbanzuke_if_not_exists():
        title = "Easy Salted Mackerel Nanban-zuke / 揚げないから簡単！塩さばの南蛮漬け"

        instructions_text = (
            "EN:\n"
            "1) Cut salted mackerel into 2 pieces and coat with starch.\n"
            "2) Slice onion thinly; julienne carrot.\n"
            "3) In a microwave-safe bowl, mix Nanban sauce (vinegar + water + sugar + soy sauce).\n"
            "  Add onion & carrot, cover loosely, microwave ~3 min (600W).\n"
            "4) Heat oil in a pan. Cook mackerel skin-side down ~3 min, flip and cook 2–3 min.\n"
            "5) Plate the mackerel and pour the warm Nanban vegetables/sauce on top.\n\n"
            "JP:\n"
            "1) 塩さばは半分に切って片栗粉をまぶす。玉ねぎは薄切り、にんじんは細切り。\n"
            "2) 耐熱ボウルに南蛮だれ（酢＋水＋砂糖＋しょうゆ）を混ぜ、玉ねぎ・にんじんを入れる。\n"
            "   ふんわりラップしてレンジ(600W)で約3分加熱。\n"
            "3) フライパンに油を熱し、さばを皮目から中火で3分焼く。裏返して2〜3分焼く。\n"
            "4) 器に盛り、(2)の南蛮だれ野菜をかける。\n"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL 防止（Postgre の NOT NULL 対策）
        recipe.description = "Non-fried salted mackerel nanban-zuke (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Sour-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving = 2人分の半分) ----
        # ⚠ kcal 計算したいなら "nutrition_master の key" と同じ名前に寄せる
        items = [
            ("salted mackerel", 120, "g"),   # 目安: 1人前分（後で調整OK）
            ("katakuriko", 0.5, "tbsp"),
            ("onion", 0.25, "piece"),        # 2人分=1/2個 → 1人分=1/4個
            ("carrot", 0.17, "piece"),       # 2人分=1/3本 → 1人分≈1/6本
            ("oil", 0.5, "tbsp"),

            # Nanban sauce
            ("vinegar", 1, "tbsp"),
            ("water", 1, "tbsp"),
            ("sugar", 0.5, "tbsp"),
            ("soy sauce", 1, "tsp"),
            ("red chili", 0.25, "piece"),    # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal は「後で計算する」方針なら、ここでは NULL 防止だけ
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Saba Tatsuta-age / さばの竜田揚げ (1 serving)
    # =========================
    def create_saba_tatsutaage_if_not_exists():
        title = "Saba Tatsuta-age / さばの竜田揚げ"

        instructions_text = (
            "EN:\n"
            "1) Cut mackerel into 2–3 pieces and pat dry.\n"
            "2) Mix soy sauce + sugar + grated ginger juice. Marinate fish 20–60 min (not included in cook time).\n"
            "3) Lightly wipe moisture, coat with potato starch.\n"
            "4) Heat oil to about 170°C and fry 1–2 min, spoon oil over the top.\n"
            "5) Flip and fry 2–3 min more. Serve with sudachi if you like.\n\n"
            "JP:\n"
            "1) さばは2～3等分に切り、水気と血をふき取る。\n"
            "2) （A）しょうゆ＋砂糖＋しょうが（絞り汁）に絡め、20～60分冷蔵庫で漬ける（漬け込み時間は調理時間に含まれない）。\n"
            "3) 水気をかるくふいて、片栗粉をまぶす。\n"
            "4) 油を170℃前後に熱し、1〜2分揚げる（上から油をかけながら）。\n"
            "5) 返して2〜3分揚げ、器に盛る（好みですだち）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（必ず入れる）
        recipe.description = "Japanese-style mackerel tatsuta-age (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15  # doc: 15分+（漬け込み時間は含まれない）
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # docは2人分: さば200g, しょうゆ大さじ1.5, 砂糖小さじ2, しょうが6g, 片栗粉大さじ4～5, 揚げ油1カップ :contentReference[oaicite:1]{index=1}
        # 1人前に換算（計算しやすいよう g/ml に寄せる）
        items = [
            ("mackerel", 100, "g"),
            ("katakuriko", 18, "g"),     # 片栗粉 大さじ約2.25相当（目安）
            ("oil", 15, "g"),            # 揚げ油は吸油分だけ目安で入れる（0にするとkcal低すぎになりやすい）
            ("soy sauce", 11, "ml"),     # 大さじ0.75 ≒ 11ml
            ("sugar", 4, "g"),           # 小さじ1 ≒ 4g
            ("ginger", 3, "g"),          # 6gの半分
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # kcal未計算でもNULLにしない
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Microwave Mackerel Miso Simmer / レンジで簡単煮魚！さばのみそ煮 (1 serving)
    # =========================
    def create_saba_misoni_if_not_exists():
        title = "Microwave Mackerel Miso Simmer / レンジで簡単煮魚！さばのみそ煮"

        instructions_text = (
            "EN:\n"
            "1) Score the mackerel (cross cuts). Sprinkle (A) sake + salt, rest ~5 min, then pat dry.\n"
            "2) Cut scallions into ~5cm pieces.\n"
            "3) Mix (B) miso sauce in a microwave-safe dish. Add mackerel and coat well.\n"
            "4) Add scallions, cover loosely, microwave (600W) for 5 min.\n"
            "5) Take out, spoon sauce over fish, cover again and rest 2 min (carryover heat).\n\n"
            "JP:\n"
            "1) さばに十字の切り込みを入れ、(A) 酒＋塩をふって5分おき、水気を拭き取る。\n"
            "2) ねぎ（長ねぎ/青ねぎ）は5cm長さに切る。\n"
            "3) 耐熱皿に(B) 煮汁を混ぜ、さばを加えて全体に絡める。\n"
            "4) ねぎを加え、ふんわりラップしてレンジ(600W)で5分加熱。\n"
            "5) 取り出してたれを絡め、再びラップしてそのまま2分置く。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（必ず入れる）
        recipe.description = "Microwave miso-simmered mackerel (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving = 2人分の半分) ----
        items = [
            ("mackerel", 100, "g"),
            ("scallions", 15, "g"),

            ("sake", 15, "ml"),
            ("salt", 0.5, "g"),

            ("miso", 18, "g"),
            ("mirin", 15, "ml"),
            ("sake", 15, "ml"),
            ("soy sauce", 5, "ml"),
            ("sugar", 4, "g"),
            ("ginger", 2, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal未計算でもNULLにしない
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Saba Simmered in Sauce / さばのソース煮 (1 serving)
    # =========================
    def create_saba_sauce_simmer_if_not_exists():
        title = "Saba Simmered in Sauce / さばのソース煮"

        instructions_text = (
            "EN:\n"
            "1) Score the skin of mackerel at 1cm intervals. Sprinkle salt + sake, rest 5 min (not included in cook time).\n"
            "2) Cut green onion into 3cm diagonal pieces. Mix simmer sauce (water + chuno sauce).\n"
            "3) Bring sauce to a boil in a pan. Pat mackerel dry and add.\n"
            "4) Simmer on low-medium; spoon sauce over fish for 5 minutes.\n"
            "5) Add green onion, cover with wet parchment/paper lid, simmer 10–20 min until thickened.\n\n"
            "JP:\n"
            "1) さばの皮に1cm幅の切り目を入れ、塩・酒をふって5分おく（この時間は調理時間に含めない）。\n"
            "2) ねぎは3cm厚さの斜め切り。煮汁（A：水＋中濃ソース）を混ぜる。\n"
            "3) フライパンに(A)を入れて中火で煮立たせ、さばの水気を拭いて加える。\n"
            "4) 弱めの中火にし、煮汁をスプーンでかけながら5分煮る。\n"
            "5) ねぎを加え、濡らしたキッチンペーパーで落としぶた。とろみが出るまで10～20分煮る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # ---- NULL防止（必ず埋める）----
        recipe.description = "Japanese-style simmered mackerel in sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 30  # doc: 30分+（塩・酒で5分おく時間は含まれない）
        recipe.taste_profile = "Savory-Sweet"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving = 2人分の半分) ----
        # 2人分: さば200g, ねぎ1本, 塩小さじ1/4, 酒大さじ2, 水1カップ, 中濃ソース大さじ5～6
        # 1人分: 半分に換算（計算しやすいよう g/ml に寄せる）
        items = [
            ("mackerel", 100, "g"),
            ("spring onion greens", 30, "g"),   # ねぎ 1/2本の目安（小さめ調整OK）

            ("salt", 0.6, "g"),                 # 小さじ1/8 目安
            ("sake", 15, "ml"),                 # 大さじ1 = 15ml

            ("water", 120, "ml"),               # 1/2カップ ≒ 120ml
            ("worcestershire sauce", 45, "ml"), # 中濃ソース 2.5～3 tbsp ≒ 38～45ml（ここは45mlに寄せ）
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal 未計算でも NULL にしない
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Shime Saba (Vinegar-marinated Mackerel) / しめさば (1 serving)
    # =========================
    def create_shime_saba_if_not_exists():
        title = "Shime Saba / しめさば"

        instructions_text = (
            "EN:\n"
            "1) Sprinkle salt over mackerel and leave ~15 minutes.\n"
            "2) Rinse/wipe off salt and moisture.\n"
            "3) Soak in vinegar for about 45–60 minutes.\n"
            "4) Pat dry, slice, and serve with daikon, cucumber, and seaweed.\n"
            "5) Dip with soy sauce if you like.\n\n"
            "JP:\n"
            "1) さばに強めに塩をふり、約15分おく。\n"
            "2) 塩と水気を洗い流す/ふき取る。\n"
            "3) 酢に45〜60分ほど漬ける。\n"
            "4) 水気をふき、食べやすく切って大根・きゅうり・海草と盛る。\n"
            "5) 好みでしょうゆをつけて食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（PostgreSQLで instructions は nullable=False）
        recipe.description = "Vinegar-marinated mackerel (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 30  # + marinating time
        recipe.taste_profile = "Sour-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        #  kcal計算を正しくするため、できるだけ nutrition_master の key に寄せる
        items = [
            ("mackerel", 150, "g"),          # さば（生食用）
            ("salt", 0.5, "tsp"),
            ("vinegar", 40, "ml"),
            ("daikon", 40, "g"),
            ("cucumber", 60, "g"),
            ("seaweed mix", 5, "g"),
            ("soy sauce", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # kcal は後で計算して入れる想定なので NULL だけ回避
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salted Mackerel Quick Sweet-Sour Stir-fry / 塩さばのさっぱり揚げ (1 serving)
    # =========================
    def create_saba_sappari_age_if_not_exists():
        title = "Salted Mackerel Quick Sweet-Sour / 塩さばのさっぱり揚げ"

        instructions_text = (
            "EN:\n"
            "1) Remove small bones from salted mackerel and cut into bite-size pieces.\n"
            "2) Mix (A) sake + mirin + grated ginger; add mackerel and rest ~5 minutes.\n"
            "3) Drain moisture and coat with potato starch.\n"
            "4) Pan-fry in oil until cooked through.\n"
            "5) Wipe excess oil, add (B) sauce (mirin + vinegar + soy sauce) and toss quickly.\n"
            "6) Finish with sesame seeds.\n\n"
            "JP:\n"
            "1) 塩さばは骨を除き、一口大に切る。\n"
            "2) (A) 酒＋みりん＋おろししょうがを絡め、約5分おく。\n"
            "3) 水気をきり、片栗粉をまぶす。\n"
            "4) フライパンで揚げ焼きして火を通す。\n"
            "5) 余分な油を拭き、(B) みりん＋酢＋しょうゆを加えて手早く絡める。\n"
            "6) 仕上げに白ごまをふる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Salted mackerel quick sweet-sour stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Sweet-Sour"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving = 2人分の半分) ----
        items = [
            ("salted mackerel", 150, "g"),      # 1尾分の半分目安（後で調整OK）
            ("katakuriko", 1.5, "tbsp"),
            ("oil", 1, "tbsp"),
            ("sesame seeds", 0.25, "tbsp"),

            # (A)
            ("sake", 0.5, "tbsp"),
            ("mirin", 0.5, "tbsp"),
            ("ginger", 0.25, "tbsp"),

            # (B)
            ("mirin", 1, "tbsp"),
            ("vinegar", 0.5, "tbsp"),
            ("soy sauce", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal は後で計算する想定 → NULLだけ防ぐ
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Saba & Potato Lemon Stir-fry / さばとじゃがいものレモン炒め (1 serving)
    # =========================
    def create_saba_potato_lemon_stirfry_if_not_exists():
        title = "Saba & Potato Lemon Stir-fry / さばとじゃがいものレモン炒め"

        instructions_text = (
            "EN:\n"
            "1) Cut potatoes into bite-size pieces. Microwave until tender (or boil).\n"
            "2) Cut mackerel into chunks; pat dry.\n"
            "3) Heat oil in a pan, cook mackerel until browned.\n"
            "4) Add potatoes and stir-fry.\n"
            "5) Season with salt & pepper, add lemon juice (and zest if you like).\n"
            "6) Finish with parsley (optional).\n\n"
            "JP:\n"
            "1) じゃがいもは一口大に切り、レンジで柔らかくする（または下ゆで）。\n"
            "2) さばは食べやすく切り、水気をふき取る。\n"
            "3) フライパンに油を熱し、さばを焼き色がつくまで焼く。\n"
            "4) じゃがいもを加えて炒め合わせる。\n"
            "5) 塩こしょうで味を調え、レモン汁（好みで皮）を加える。\n"
            "6) 仕上げにパセリ（お好み）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（instructions は nullable=False）
        recipe.description = "Mackerel and potato lemon stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Fresh-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal 計算しやすいように key をシンプルに & g/ml 寄せ
        items = [
            ("mackerel", 120, "g"),
            ("potato", 150, "g"),
            ("oil", 10, "g"),          # 吸油量の目安
            ("lemon", 0.5, "piece"),   # または lemon juice 15ml に変えてもOK
            ("salt", 1, "pinch"),
            ("black pepper", 1, "pinch"),
            ("parsley", 2, "g"),       # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # kcal は後で計算する想定 → NULLだけ防ぐ
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Microwave Mackerel Soy Simmer / レンジでさばのしょうゆ煮 (1 serving)
    # =========================
    def create_saba_shoyu_ni_if_not_exists():
        title = "Microwave Mackerel Soy Simmer / レンジでさばのしょうゆ煮"

        instructions_text = (
            "EN:\n"
            "1) Score the skin of mackerel. Pat dry.\n"
            "2) In a microwave-safe dish, mix sauce (soy sauce + mirin + sake + sugar + water).\n"
            "3) Add mackerel and coat well. Add sliced ginger.\n"
            "4) Cover loosely and microwave (600W) about 5–6 minutes.\n"
            "5) Spoon sauce over the fish, rest 2 minutes, then serve.\n\n"
            "JP:\n"
            "1) さばの皮に切り込みを入れ、水気をふき取る。\n"
            "2) 耐熱皿に煮汁（しょうゆ＋みりん＋酒＋砂糖＋水）を混ぜる。\n"
            "3) さばを入れて絡め、しょうがをのせる。\n"
            "4) ふんわりラップしてレンジ(600W)で約5〜6分加熱。\n"
            "5) 取り出して煮汁をかけ、2分おいてから盛り付ける。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Microwave soy-simmered mackerel (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Sweet"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate; g/ml preferred for kcal calc) ----
        items = [
            ("mackerel", 120, "g"),
            ("soy sauce", 10, "ml"),   # ~2 tsp
            ("mirin", 15, "ml"),       # 1 tbsp
            ("sake", 15, "ml"),        # 1 tbsp
            ("sugar", 4, "g"),         # 1 tsp
            ("water", 30, "ml"),
            ("ginger", 3, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal NULL防止（後で計算して上書き）
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Saba Curry Saute / さばのカレーソテー (1 serving)
    # =========================
    def create_saba_curry_saute_if_not_exists():
        title = "Saba Curry Saute / さばのカレーソテー"

        instructions_text = (
            "EN:\n"
            "1) Pat mackerel dry. Sprinkle curry powder + salt & pepper.\n"
            "2) Lightly coat with flour (optional but helps browning).\n"
            "3) Heat oil in a pan and cook mackerel skin-side down until browned.\n"
            "4) Flip and cook through.\n"
            "5) Serve with lemon and salad if desired.\n\n"
            "JP:\n"
            "1) さばの水気をふき、カレー粉＋塩こしょうをふる。\n"
            "2) 好みで薄力粉を薄くまぶす（焼き色がつきやすい）。\n"
            "3) フライパンに油を熱し、皮目から焼き色がつくまで焼く。\n"
            "4) 返して中まで火を通す。\n"
            "5) 好みでレモンやサラダを添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Curry-flavored pan-sauteed mackerel (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Spiced"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("mackerel", 120, "g"),
            ("curry powder", 2, "g"),
            ("salt", 1, "pinch"),
            ("black pepper", 1, "pinch"),
            ("flour", 10, "g"),      # optional coating
            ("oil", 5, "g"),         # absorbed estimate
            ("lemon", 0.25, "piece") # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # kcal NULL防止（後で計算して上書き）
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Shake
    # =========================
    # Salmon & Cabbage Umadashi Steam / 鮭とキャベツの旨だし蒸し (1 serving)
    # =========================
    def create_salmon_cabbage_umadashi_steam_if_not_exists():
        title = "Salmon & Cabbage Umadashi Steam / 鮭とキャベツの旨だし蒸し"

        instructions_text = (
            "EN:\n"
            "1) Cut salmon and cabbage into bite-size pieces. Separate maitake.\n"
            "2) Put cabbage in a pan, place salmon and maitake on top.\n"
            "3) Add sake + water, cover and steam 4–5 minutes.\n"
            "4) Serve with dashi soy sauce; add butter/pepper if you like.\n\n"
            "JP:\n"
            "1) 生鮭とキャベツを一口大に切り、まいたけは小房に分ける。\n"
            "2) フライパンにキャベツ→鮭→まいたけの順にのせる。\n"
            "3) 酒＋水を回しかけ、ふたをして4～5分蒸す。\n"
            "4) だししょうゆでいただく。好みでバター/黒こしょう。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' exists -> FORCE updating (kcal/time/instructions)")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)
            db.session.flush()

        #  NULL防止 +  常に上書き更新（existsでも確実に反映）
        recipe.description = "Steamed salmon with cabbage & maitake (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Light-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        #  ここが一番大事：最後に必ず固定で入れる（62に戻らない）
        recipe.total_calories = 134

        db.session.flush()

        # reset ingredients（update safe）
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        #  unit を g/ml に寄せる（計算系があってもブレにくい）
        items = [
            ("salmon", 80, "g"),
            ("cabbage", 150, "g"),
            ("maitake", 50, "g"),
            ("sake", 25, "ml"),
            ("water", 25, "ml"),
            ("dashi soy sauce", 15, "ml"),
            ("butter", 5, "g"),            # optional
            ("black pepper", 0.5, "g"),    # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()

        #  反映確認（seed実行直後にDB値を表示）
        check = Recipe.query.filter_by(title=title, user_id=user.id).first()
        print(f"[CHECK] total_calories in DB = {check.total_calories} (should be 134)")

    # =========================
    # Butter Soy Salmon & Potatoes / バターじょうゆ香る！鮭じゃが (1 serving)
    # =========================
    def create_sake_jaga_butter_soy_if_not_exists():
        title = "Butter Soy Salmon & Potatoes / バターじょうゆ香る！鮭じゃが"

        instructions_text = (
            "EN:\n"
            "1) Cut salmon into bite-size pieces and coat lightly with flour.\n"
            "2) Cut potatoes into chunks; cut onion into wedges.\n"
            "3) Heat oil in a pan, sear salmon on both sides. Add potatoes and onion, stir-fry.\n"
            "4) Add (A), bring to a boil, skim foam, cover (drop-lid/foil) and simmer 10–15 min.\n"
            "5) Remove lid and simmer ~3 min until sauce reduces.\n"
            "6) Serve, top with butter, sprinkle black pepper; add sliced green onion if you like.\n\n"
            "JP:\n"
            "1) 鮭をひと口大に切り、薄力粉をまぶす。\n"
            "2) じゃがいもは一口大、玉ねぎはくし形に切る。\n"
            "3) フライパンに油を熱し、鮭を両面焼き色がつくまで焼く。じゃがいも・玉ねぎを加えて炒める。\n"
            "4) （A）を加えて煮立て、アクを取り、落としぶた（または穴あきホイル）で10～15分煮る。\n"
            "5) 落としぶたを取り、煮汁が少なくなるまで3分ほど煮る。\n"
            "6) 器に盛り、バター・黒こしょう。好みで青ねぎを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（recipes.instructions は nullable=False）
        recipe.description = "Butter-soy flavored salmon & potatoes (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving; scaled from 2人分ベースで約1/2) ----
        items = [
            ("salmon", 100, "g"),          # from 200g (2～3人分) -> ~1/2
            ("potato", 150, "g"),          # from 300g -> ~1/2
            ("onion", 50, "g"),            # from 100g -> ~1/2
            ("flour", 0.5, "tsp"),         # 薄力粉 小さじ1 -> 1/2
            ("oil", 1.5, "tsp"),           # サラダ油 大さじ1 -> 1/2 = 大さじ1/2 = 小さじ1.5
            ("butter", 5, "g"),            # 10g -> 1/2
            ("black pepper", 1, "pinch"),
            ("spring onion greens", 0.25, "piece"),  # optional

            # (A)
            ("water", 100, "ml"),          # 200ml -> 1/2
            ("soy sauce", 1, "tbsp"),      # 大さじ2 -> 1/2
            ("mirin", 1, "tbsp"),          # 大さじ2 -> 1/2
            ("sugar", 1.5, "tsp"),         # 大さじ1 -> 1/2 = 小さじ1.5
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal: doc value (per person) = 267kcal
        recipe.total_calories = 267

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salmon Fried Rice / 鮭のチャーハン (1 serving)
    # =========================
    def create_salmon_fried_rice_if_not_exists():
        title = "Salmon Fried Rice / 鮭のチャーハン"

        instructions_text = (
            "EN:\n"
            "1) Grill/bake the salmon, remove skin & bones, then flake.\n"
            "2) Slice green onion.\n"
            "3) Mix warm rice with mirin.\n"
            "4) Heat oil, add beaten egg, salmon, onion, and rice; stir-fry.\n"
            "5) Season with salt, pepper, and soy sauce.\n\n"
            "JP:\n"
            "1) 鮭を焼き、皮と骨を取り、ほぐす。\n"
            "2) 青ねぎは5mm長さに切る。\n"
            "3) 温かいご飯にみりんを加えて混ぜる。\n"
            "4) 油を熱し、溶き卵→鮭→ねぎ→ご飯の順に入れて炒める。\n"
            "5) 塩・こしょう・しょうゆで味を調える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止 (recipes.instructions は nullable=False)
        recipe.description = "Salmon fried rice (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # 元レシピ(2人分)を1人分にざっくり半分に調整
        items = [
            ("white rice", 150, "g"),          # ご飯 300g -> 150g
            ("salmon", 50, "g"),               # 塩鮭 1/2切れ -> 約50g目安
            ("spring onion greens", 2, "piece"),  # 青ねぎ 4本 -> 2本
            ("egg", 0.5, "piece"),             # 卵 1個 -> 1/2個（float OK）
            ("mirin", 0.5, "tsp"),             # みりん 小さじ1 -> 0.5
            ("salt", 0.25, "tsp"),
            ("pepper", 0.25, "tsp"),
            ("soy sauce", 0.5, "tsp"),         # しょうゆ 小さじ1 -> 0.5
            ("oil", 0.75, "tbsp"),             # 油 大さじ1.5 -> 0.75
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal は今はSQL更新したくないって言ってたので NULLだけ防止
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salmon Fried Rice / 鮭のチャーハン (1 serving)
    # =========================
    def create_sake_fried_rice_if_not_exists():
        title = "Salmon Fried Rice / 鮭のチャーハン"

        instructions_text = (
            "EN:\n"
            "1) Grill the salted salmon, remove skin/bones, and flake.\n"
            "2) Cut green onion into ~5mm pieces.\n"
            "3) Mix warm rice with mirin.\n"
            "4) Heat oil in a pan, add beaten egg, flaked salmon, green onion, and rice.\n"
            "5) Stir-fry until rice becomes fluffy; season with salt, pepper, and soy sauce.\n\n"
            "JP:\n"
            "1) 鮭は焼き、粗熱が取れたら皮と骨を取り、ほぐす。\n"
            "2) ねぎは5mm長さに切る。\n"
            "3) ご飯にみりんを加え、混ぜる。\n"
            "4) フライパンに油を熱し、溶き卵・鮭・ねぎ・ご飯を入れて炒める。\n"
            "5) ご飯がぱらっとしたら、塩・こしょう・しょうゆで味を調える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止 (recipes.instructions は nullable=False)
        recipe.description = "Salmon fried rice (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20   # doc: 20分
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # doc is "2人分" so I scaled roughly to 1 serving (半分) for rice & seasonings
        items = [
            ("cooked rice (serving)", 150, "g"),     # 300g / 2
            ("salted salmon", 0.25, "piece"),        # doc: 1/2切れ for 2人分 -> 1/4切れ for 1人前 (small amount)
            ("spring onion greens", 2, "piece"),     # 4本 / 2
            ("egg", 0.5, "piece"),                   # 1個 / 2
            ("mirin", 0.5, "tsp"),                   # 小さじ1 / 2
            ("soy sauce", 0.5, "tsp"),               # 小さじ1 / 2
            ("oil", 2.25, "tsp"),                    # 大さじ1と1/2 = 4.5tsp -> /2 = 2.25tsp
            ("salt", 1, "pinch"),
            ("pepper", 1, "pinch"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # user said: "I don't want to do update kcal in sql"
        # -> keep existing value; only avoid NULL if needed
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salmon Yakizuke / 鮭の焼漬 (1 serving)
    # =========================
    def create_salmon_yakizuke_if_not_exists():
        title = "Salmon Yakizuke / 鮭の焼漬"

        instructions_text = (
            "EN:\n"
            "1) Cut salmon into 3–4cm pieces. Pan-sear (skin side first) until skin is crisp, about 10 min.\n"
            "2) In a small pot, boil sake + mirin to remove alcohol.\n"
            "3) Add sugar and dissolve. Add soy sauce and bring to a quick boil, then cool completely.\n"
            "4) Put the cooled sauce and cooked salmon into a container; marinate about 1 hour.\n"
            "   (Keep in fridge up to ~1 week.)\n\n"
            "JP:\n"
            "1) 生鮭を3～4cm幅に切り、フライパンで皮をパリッとさせるように焼く（約10分）。\n"
            "2) 小鍋に酒・みりんを入れて沸騰させ、アルコールを飛ばす。\n"
            "3) 砂糖を加えて溶かし、しょうゆを加えてひと煮立ちさせて冷ます。\n"
            "4) 保存容器にタレと焼いた鮭を入れ、1時間ほど漬ける（冷蔵で約1週間保存可）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（instructions は nullable=False）
        recipe.description = "Japanese marinated seared salmon (1 serving / 一人前). *Includes ~60 min marinate time."
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20  # + marinate time (about 60 min) is written in instructions
        recipe.taste_profile = "Sweet-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients (update safe)
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving; scaled from ~4 servings) ----
        items = [
            ("salmon", 100, "g"),        # 400g / 4
            ("sake", 0.5, "tbsp"),       # 大さじ2 / 4
            ("mirin", 0.5, "tbsp"),      # 大さじ2 / 4
            ("sugar", 0.5, "tbsp"),      # 大さじ2 / 4 (use normal sugar key)
            ("soy sauce", 1, "tbsp"),    # 大さじ4 / 4
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal: SQL update မလုပ်ချင်ဘူးဆိုရင် 0 ထားလို့ရ
        # doc kcal ကို lock ချင်ရင် 122 ထား
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salmon & Root Vegetable Simmer / 鮭と根菜の煮物 (1 serving)
    # =========================
    def create_salmon_root_veg_simmer_if_not_exists():
        title = "Salmon & Root Vegetable Simmer / 鮭と根菜の煮物"

        instructions_text = (
            "EN:\n"
            "1) Cut salmon into bite-size pieces. Prepare root vegetables (carrot, daikon, burdock, etc.)\n"
            "   and cut into similar sizes for even cooking.\n"
            "2) Heat a little oil, lightly sear salmon (optional) then set aside.\n"
            "3) In a pot, add vegetables and simmer with dashi (or water) + soy sauce + mirin + sugar.\n"
            "4) Add salmon back in and simmer gently until vegetables are tender.\n"
            "5) Taste and adjust seasoning. Serve warm.\n\n"
            "JP:\n"
            "1) 鮭を一口大に切る。根菜（にんじん、大根、ごぼう等）も食べやすい大きさに切る。\n"
            "2) 少量の油で鮭を軽く焼き付け（省略可）、いったん取り出す。\n"
            "3) 鍋に根菜を入れ、だし（または水）＋しょうゆ＋みりん＋砂糖で煮る。\n"
            "4) 鮭を戻し入れ、根菜が柔らかくなるまで弱火で煮る。\n"
            "5) 味を調えて盛り付ける。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（instructions は nullable=False）
        recipe.description = "Japanese-style simmered salmon with root vegetables (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 30
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving; reasonable estimate) ----
        # ※ root vegetables are flexible; keep keys simple for nutrition matching
        items = [
            ("salmon", 120, "g"),
            ("daikon", 120, "g"),
            ("carrot", 60, "g"),
            ("burdock", 40, "g"),       # gobo
            ("oil", 1, "tsp"),          # optional sear
            ("water", 200, "ml"),       # or dashi
            ("soy sauce", 1, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("sugar", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal: SQL update မလုပ်ချင်ဘူးဆိုရင် 0 (NULL防止)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salmon & Spring Vegetables Lemon Stir-fry / 鮭と春野菜のさっぱりレモン炒め (1 serving)
    # =========================
    def create_salmon_spring_veg_lemon_stirfry_if_not_exists():
        title = "Salmon & Spring Vegetables Lemon Stir-fry / 鮭と春野菜のさっぱりレモン炒め"

        instructions_text = (
            "EN:\n"
            "1) Slice celery, cut onion into wedges, slice garlic. Remove strings from snap peas.\n"
            "2) Soak salmon briefly in sake (~10 min). Pat dry, cut bite-size, coat lightly with starch.\n"
            "3) Pan-fry salmon in half the oil until both sides are lightly browned.\n"
            "4) Wipe excess oil. Add remaining oil + garlic on low heat, then add vegetables.\n"
            "5) Cover and steam-cook on low heat ~5 min.\n"
            "6) Return salmon, add sauce (soy + mirin + lemon juice + sugar). Gently stir until liquid reduces.\n\n"
            "JP:\n"
            "1) セロリは斜め切り、玉ねぎはくし形、にんにくは輪切り。スナップえんどうは筋を取る。\n"
            "2) 鮭を酒に10分ほど漬け、水気をふき一口大に切り、片栗粉をまぶす。\n"
            "3) 油の半量で鮭を焼き、両面に焼き色をつける。\n"
            "4) 余分な油を拭き、残りの油＋にんにくを弱火で熱し香りを出す。\n"
            "5) 野菜を入れてふたをし、弱火で約5分蒸し焼き。\n"
            "6) 鮭を戻し入れ、A(しょうゆ＋みりん＋レモン汁＋砂糖)を加えて汁気がなくなるまで炒める。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()
        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（recipes.instructions は nullable=False）
        recipe.description = "Refreshing salmon stir-fry with lemon flavor (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Light-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # (元レシピ2人分 -> 1人分に概ね半分)
        items = [
            ("salmon", 100, "g"),
            ("celery", 50, "g"),
            ("snap peas", 50, "g"),
            ("onion", 0.25, "piece"),
            ("garlic", 1, "clove"),
            ("sake", 0.5, "tbsp"),
            ("katakuriko", 0.5, "tbsp"),
            ("olive oil", 0.5, "tbsp"),

            # sauce (A)
            ("soy sauce", 2.5, "tsp"),     # ≒ 0.83 tbsp
            ("mirin", 1.5, "tsp"),         # 0.5 tbsp
            ("lemon juice", 1.0, "tsp"),   # ≒ 0.33 tbsp
            ("sugar", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcalは後で計算する運用なら、とりあえずNULL回避だけ
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Potato Broccoli & Salmon Shiboritate Soy Sauce Butter Sauté
    # / じゃがいもブロッコリーと鮭のしぼ生焼き (1 serving)
    # =========================
    def create_salmon_potato_broccoli_shiboritate_if_not_exists():
        title = "Potato Broccoli & Salmon Shiboritate Soy Butter / じゃがいもブロッコリーと鮭のしぼ生焼き"

        instructions_text = (
            "EN:\n"
            "1) Cut potato into big bite-size pieces. Microwave (600W) 3–4 min until slightly tender.\n"
            "2) Cut broccoli into florets; peel thick stem and cut into sticks.\n"
            "3) Heat oil, sauté potato + broccoli ~2 min.\n"
            "4) Add salmon, cook ~2 min per side until browned.\n"
            "5) Cover and steam on low 3–4 min, turning once, until cooked through.\n"
            "6) Put broccoli on top, raise heat, add soy sauce around the pan; toss briefly.\n"
            "7) Serve and top with butter.\n\n"
            "JP:\n"
            "1) じゃがいもを大きめ一口大に切り、600Wで3〜4分レンジ加熱して下ゆで。\n"
            "2) ブロッコリーは小房に分け、茎は厚めに皮をむいて拍子木切り。\n"
            "3) 油でじゃがいも・ブロッコリーを約2分炒める。\n"
            "4) 鮭を加えて両面2分ずつ焼く。\n"
            "5) ふたをして弱火で3〜4分蒸し焼き（途中で返す）。\n"
            "6) 強火にして鍋肌からしょうゆを回し入れ、手早くからめる。\n"
            "7) 器に盛り、バターをのせる。\n"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（update の時も必ず入れる）
        recipe.description = "Salmon sautéed with potato & broccoli, finished with soy sauce and butter (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Butter"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimated from 2-3 servings) ----
        # kcal မလွဲအောင် standard key names သုံး
        items = [
            ("potato", 80, "g"),
            ("salmon", 70, "g"),
            ("broccoli", 90, "g"),
            ("oil", 1, "tsp"),
            ("soy sauce", 0.5, "tbsp"),
            ("butter", 4, "g"),
            ("salt", 0.2, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal NULL မဖြစ်အောင် (calculation script က နောက်မှ update လုပ်နိုင်)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salmon & Mushrooms Butter Soy Stir-fry / きのこと鮭のバターしょうゆ炒め (1 serving)
    # =========================
    def create_salmon_mushrooms_butter_soy_if_not_exists():
        title = "きのこと鮭のバターしょうゆ炒め / Salmon & Mushrooms Butter Soy Stir-fry"

        instructions_text = (
            "EN:\n"
            "1) Cut salmon into bite-size pieces. Sprinkle cooking sake and rest ~5 min.\n"
            "   Pat dry, then lightly coat with flour.\n"
            "2) Split shimeji into small clusters. Cut eringi into wedges.\n"
            "3) Heat oil in a pan. Pan-fry salmon on both sides.\n"
            "4) Add mushrooms and stir-fry.\n"
            "5) When cooked, add soy sauce to coat, then add butter.\n"
            "6) Plate and pour remaining sauce over.\n\n"
            "JP:\n"
            "1) 鮭は一口大に切り、酒をふって5分ほどおく。水けを拭き取り、小麦粉をまぶす。\n"
            "2) しめじは小房に分け、エリンギはくし形に切る。\n"
            "3) フライパンに油を中火で熱し、鮭を両面焼く。\n"
            "4) エリンギ、しめじを加えて炒める。\n"
            "5) 火が通ったらしょうゆを加えてからめ、バターを加える。\n"
            "6) 器に盛り、残ったたれをかける。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止: exists/new ဘယ် case မဆို အောက်က field တွေကို “အမြဲ” set လုပ်
        recipe.description = "Salmon and mushrooms stir-fry with butter soy sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Buttery"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # 元は2人分 → 1人分に半分へ (目安)
        items = [
            ("salmon", 1, "piece"),          # 生鮭 2切れ → 1切れ :contentReference[oaicite:1]{index=1}
            ("shimeji", 40, "g"),            # 80g → 40g :contentReference[oaicite:2]{index=2}
            ("eringi", 45, "g"),             # 90g → 45g :contentReference[oaicite:3]{index=3}
            ("sake", 1, "tbsp"),             # 酒 適量 → 目安 1 tbsp :contentReference[oaicite:4]{index=4}
            ("flour", 8, "g"),               # 小麦粉 適量 → 目安 8g :contentReference[oaicite:5]{index=5}
            ("oil", 0.5, "tbsp"),            # 大さじ1 → 0.5 tbsp :contentReference[oaicite:6]{index=6}
            ("soy sauce", 0.5, "tbsp"),      # 大さじ1 → 0.5 tbsp :contentReference[oaicite:7]{index=7}
            ("butter", 5, "g"),              # 10g → 5g :contentReference[oaicite:8]{index=8}
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # total_calories ကို NULL မဖြစ်အောင် (kcal ကို နောက်ပိုင်း calculate script နဲ့တွက်ချင်လည်းရ)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Salmon & Cabbage Umadashi Steam / 鮭とキャベツの旨だし蒸し (1 serving)
    # =========================
    def create_salmon_cabbage_umadashi_steam_if_not_exists():
        title = "Salmon & Cabbage Umadashi Steam / 鮭とキャベツの旨だし蒸し"

        instructions_text = (
            "EN:\n"
            "1) Cut salmon and cabbage into bite-size pieces. Separate maitake into small clusters.\n"
            "2) Spread cabbage in a pan, place salmon and maitake on top.\n"
            "3) Pour sake + water, cover and steam 4–5 minutes until cooked.\n"
            "4) Serve and drizzle dashi soy sauce. Optional: add butter and black pepper.\n\n"
            "JP:\n"
            "1) 鮭とキャベツを一口大に切り、まいたけは小房に分ける。\n"
            "2) フライパンにキャベツを広げ、鮭・まいたけをのせる。\n"
            "3) 酒＋水を回しかけ、ふたをして4〜5分蒸し焼きにする。\n"
            "4) だししょうゆをかけて食べる。好みでバター・黒こしょうもOK。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（instructions は recipes.instructions が nullable=False なので必須）
        recipe.description = "Steamed salmon and cabbage with umami dashi soy sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # 元レシピ(2〜3人分)をざっくり半分で1人前に寄せた目安
        items = [
            ("salmon", 100, "g"),
            ("cabbage", 150, "g"),
            ("maitake", 60, "g"),
            ("sake", 25, "ml"),
            ("water", 25, "ml"),
            ("dashi soy sauce", 1, "tbsp"),
            ("butter", 5, "g"),          # optional
            ("black pepper", 0.25, "tsp") # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        #  kcal ကို အခုချက်ချင်း SQL ထဲမှာ မပြင်ချင်ဘူးဆိုတော့ မထိဘူး (NULL/0 ဖြစ်နေလည်း OK)
        db.session.commit()
        print(f"Created/Updated: {title}")
    #Hoke
    # =========================
    # Hokke Tsumire Soup / ホッケのつみれ汁 (1 serving)
    # =========================
    def create_hokke_tsumire_soup_if_not_exists():
        title = "Hokke Tsumire Soup / ホッケのつみれ汁"

        instructions_text = (
            "EN:\n"
            "1) Cut vegetables into bite-size pieces. (Keep green part of leek to reduce fish smell if you like.)\n"
            "2) In a pot, add dashi + soy sauce + grated ginger and bring to a simmer.\n"
            "3) Add vegetables (except green onion topping) and cook until tender.\n"
            "4) Mix a pinch of salt into hokke mince, shape into small balls, and drop into the soup.\n"
            "5) Add tofu cubes, simmer until cooked, adjust taste, and top with sliced green onion.\n\n"
            "JP:\n"
            "1) 野菜を食べやすい大きさに切る。白ねぎの青い部分は臭み取りに使ってもOK。\n"
            "2) だし汁＋醤油＋すりおろし生姜を鍋に入れて火にかける。\n"
            "3) 青ねぎ以外の野菜を入れて煮る。\n"
            "4) ホッケのすり身に塩を混ぜ込み、丸めて鍋に入れる。\n"
            "5) 豆腐も入れて煮て、味を整え、青ねぎを散らして完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（instructions は nullable=False）
        recipe.description = "Hokke fish-ball soup (tsumire-jiru) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Light-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, approx from 4 servings) ----
        items = [
            ("hokke mince", 38, "g"),         # ホッケのすり身150g / 4
            ("tofu", 75, "g"),               # 豆腐1/2丁 → ざっくり 75g
            ("carrot", 20, "g"),
            ("daikon", 40, "g"),
            ("enoki mushroom", 30, "g"),
            ("leek", 30, "g"),
            ("green onion", 5, "g"),
            ("dashi stock", 175, "ml"),      # 700ml / 4
            ("soy sauce", 0.5, "tbsp"),      # 大さじ2 / 4
            ("ginger (grated)", 0.125, "tsp"),  # 小さじ1/2 / 4
            ("salt", 1, "pinch"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # total_calories は今は触らない（あとで計算スクリプトを回す運用でOK）
        recipe.total_calories = 200
        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke Kabayaki / ホッケの蒲焼き (1 serving)
    # =========================
    def create_hokke_kabayaki_if_not_exists():
        title = "Hokke Kabayaki / ホッケの蒲焼き"

        instructions_text = (
            "EN:\n"
            "1) Coat hokke fillets evenly with starch (katakuriko).\n"
            "2) Heat sesame oil in a pan. Cook skin-side down first, then flip and cook both sides.\n"
            "3) Mix sauce (soy sauce + mirin + sake + sugar).\n"
            "4) When fish is cooked, lower heat and pour sauce around the pan.\n"
            "   Gently turn fish to coat both sides until sauce thickens.\n"
            "5) Serve and sprinkle ground sesame if you like.\n\n"
            "JP:\n"
            "1) ホッケに片栗粉を表裏まんべんなくまぶす。\n"
            "2) フライパンにごま油を熱し、皮目から焼く。火が通ったら裏返して両面焼く。\n"
            "3) タレ（醤油＋みりん＋料理酒＋砂糖）を混ぜておく。\n"
            "4) 焼けたら弱火にしてタレを回し入れ、やさしく返しながら両面に絡める。\n"
            "5) タレがとろりと絡んだら盛り付け、すり胡麻をふって完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（instructions は nullable=False）
        recipe.description = "Hokke kabayaki-style glazed fish with sweet soy sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Sweet-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # 元は2人分 → 1人分に半分（目安）
        items = [
            ("hokke", 2, "piece"),
            ("katakuriko", 0.5, "tbsp"),
            ("sesame oil", 1, "tbsp"),
            ("sesame seeds (ground)", 1, "tsp"),  # optional

            # sauce
            ("soy sauce", 0.5, "tbsp"),
            ("mirin", 0.5, "tbsp"),
            ("sake", 0.5, "tbsp"),
            ("sugar", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke Himono Karaage / ホッケの干物の唐揚げ (1 serving)
    # =========================
    def create_hokke_himono_karaage_if_not_exists():
        title = "Hokke Himono Karaage / ホッケの干物の唐揚げ"

        instructions_text = (
            "EN:\n"
            "1) Rinse dried hokke quickly (about 10 sec) and pat dry well.\n"
            "2) Sprinkle mentsuyu on the fish and cut into bite-size pieces.\n"
            "3) Coat evenly with katakuriko (starch).\n"
            "4) Heat oil on medium.\n"
            "5) Fry with skin-side up first; total about 3 min (2 min then flip 1 min).\n"
            "6) Drain oil and serve.\n\n"
            "JP:\n"
            "1) ホッケの干物を水で10秒ほど洗い、キッチンペーパーで水気をしっかり切る。\n"
            "2) 麺つゆをふりかけ、食べやすい大きさに切る。\n"
            "3) 片栗粉をしっかりまぶす。\n"
            "4) 油を中火で温める。\n"
            "5) 皮目を上にして揚げ、両面で約3分（最初2分→返して1分が目安）。\n"
            "6) 油を切って盛り付けたら完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（instructions は nullable=False）
        recipe.description = "Deep-fried dried hokke with mentsuyu flavor (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("hokke (dried)", 120, "g"),
            ("mentsuyu", 1, "tsp"),
            ("katakuriko", 1, "tbsp"),   # “適量” ကို 目安 1 tbsp ထား
            ("oil", 2, "tbsp"),          # “適量” ကို 目安 2 tbsp ထား
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke Tatsutaage / ほっけの竜田揚げ (1 serving)
    # =========================
    def create_hokke_tatsutaage_if_not_exists():
        title = "Hokke Tatsutaage / ほっけの竜田揚げ"

        instructions_text = (
            "EN:\n"
            "1) Cut hokke into bite-size pieces and pat dry.\n"
            "2) Marinate with soy sauce + sake + grated ginger for 10–15 minutes.\n"
            "3) Coat evenly with katakuriko (starch).\n"
            "4) Heat oil to medium (about 170–180°C).\n"
            "5) Fry until lightly golden and cooked through.\n"
            "6) Drain oil and serve with lemon or salad if desired.\n\n"
            "JP:\n"
            "1) ほっけを食べやすい大きさに切り、水気を拭く。\n"
            "2) しょうゆ＋酒＋おろし生姜で10〜15分下味をつける。\n"
            "3) 片栗粉をまぶす。\n"
            "4) 油を170〜180℃に熱する。\n"
            "5) こんがり揚げて火を通す。\n"
            "6) 油を切って盛り付け、好みでレモンやサラダを添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Japanese-style tatsuta-age (fried marinated hokke) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Ginger"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("hokke", 160, "g"),
            ("soy sauce", 1, "tbsp"),
            ("sake", 1, "tbsp"),
            ("ginger (grated)", 0.5, "tsp"),
            ("katakuriko", 1.5, "tbsp"),
            ("oil", 2, "tbsp"),
            ("lemon", 0.25, "piece"),  # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke Misoni / ホッケの味噌煮 (1 serving)
    # =========================
    def create_hokke_misoni_if_not_exists():
        title = "Hokke Misoni / ホッケの味噌煮"

        instructions_text = (
            "EN:\n"
            "1) Cut hokke into serving pieces. If you want less smell, briefly rinse and pat dry.\n"
            "2) In a pot, add water (or dashi), sake, mirin, sugar, and ginger. Bring to a simmer.\n"
            "3) Add hokke, cover with an otoshibuta (or parchment), and simmer.\n"
            "4) Mix miso with a little broth, then add to the pot near the end.\n"
            "5) Simmer gently (do not boil hard), reduce sauce, and serve.\n\n"
            "JP:\n"
            "1) ホッケを食べやすい大きさに切り、臭みが気になる場合はさっと洗って水気を拭く。\n"
            "2) 鍋に水（またはだし）＋酒＋みりん＋砂糖＋生姜を入れて火にかける。\n"
            "3) ホッケを入れ、落としぶたをして煮る。\n"
            "4) 味噌は煮汁で溶いてから終盤に加える。\n"
            "5) 強く沸騰させず、煮詰めて味をからめて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Hokke simmered in miso sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Miso-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("hokke", 160, "g"),
            ("water", 120, "ml"),           # or dashi stock
            ("sake", 1, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("miso", 1, "tbsp"),
            ("ginger (grated)", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke Sauce Yaki / ホッケのソース焼き (1 serving)
    # =========================
    def create_hokke_sauce_yaki_if_not_exists():
        title = "Hokke Sauce Yaki / ホッケのソース焼き"

        instructions_text = (
            "EN:\n"
            "1) Pat hokke dry. Lightly coat with flour if you want a better sear.\n"
            "2) Heat oil in a pan and cook hokke on both sides until browned and cooked through.\n"
            "3) Mix sauce: ketchup + Worcestershire sauce + soy sauce + sugar.\n"
            "4) Lower heat, pour sauce into the pan, and coat the fish quickly.\n"
            "5) Serve; add shredded cabbage or salad if you like.\n\n"
            "JP:\n"
            "1) ホッケの水気を拭き、好みで薄く小麦粉をまぶす。\n"
            "2) フライパンに油を熱し、両面を焼いて火を通す。\n"
            "3) ソース（ケチャップ＋ウスター＋しょうゆ＋砂糖）を混ぜる。\n"
            "4) 弱火にしてソースを入れ、手早くホッケに絡める。\n"
            "5) 盛り付けて完成（好みで千切りキャベツ等）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Pan-seared hokke with savory sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory-Sweet"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("hokke", 160, "g"),
            ("oil", 1, "tsp"),
            ("flour", 6, "g"),  # optional coating

            # sauce
            ("ketchup", 1, "tbsp"),
            ("worcestershire sauce", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke Chanchan-yaki / ほっけのちゃんちゃん焼き (1 serving)
    # =========================
    def create_hokke_chanchanyaki_if_not_exists():
        title = "Hokke Chanchan-yaki / ほっけのちゃんちゃん焼き"

        instructions_text = (
            "EN:\n"
            "1) Cut cabbage roughly. Slice onion and shiitake. Cut carrot thin.\n"
            "2) Mix sauce (miso + sake + sugar + grated ginger).\n"
            "3) Heat a little oil in a pan and cook hokke (skin side down) first.\n"
            "4) Add vegetables and sauce, cover and steam until cooked.\n\n"
            "JP:\n"
            "1) キャベツはざく切り、玉ねぎ・しいたけは薄切り、にんじんは薄く切る。\n"
            "2) タレ（みそ＋さけ＋砂糖＋おろししょうが）を混ぜる。\n"
            "3) フライパンに少量の油をひき、ほっけを皮目から焼く。\n"
            "4) 野菜とタレを加え、ふたをして蒸し焼きにして火を通す。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（recipes.instructions は nullable=False）
        recipe.description = "Hokke chanchan-yaki (miso steamed-fry) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # 元レシピ(2人分)を半分にして1人分に調整
        items = [
            ("hokke", 160, "g"),            # ほっけ2尾 -> 1尾
            ("cabbage", 120, "g"),           # キャベツ2枚 -> 1枚
            ("onion", 40, "g"),         # 玉ねぎ1/2 -> 1/4
            ("carrot", 15, "g"),       # にんじん1/4 -> 1/8
            ("shiitake", 20, "g"),         # しいたけ2個 -> 1個

            # sauce A (half)
            ("miso", 18, "g"),              # みそ大さじ2 -> 1
            ("sake", 7.5, "ml"),            # さけ大さじ1 -> 0.5
            ("sugar", 6, "g"),           # 砂糖大さじ1 -> 0.5
            ("ginger (grated)", 2, "g"), # 少々 -> 目安
            ("oil", 1, "tsp"),                # 焼く用
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        # total_calories ကို SQL မှာ update မလုပ်ချင်ရင်လည်း NULL မဖြစ်အောင် 0 ထားလိုက်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke & Napa Cabbage Kombu Steam / ホッケと白菜の昆布蒸し (1 serving)
    # =========================
    def create_hokke_hakusai_kombu_mushi_if_not_exists():
        title = "Hokke & Napa Cabbage Kombu Steam / ホッケと白菜の昆布蒸し"

        instructions_text = (
            "EN:\n"
            "1) Cut napa cabbage into bite-size pieces. Cut hokke into portions.\n"
            "2) Place napa cabbage in a pan, put hokke on top, and add kombu.\n"
            "3) Add sake (and a little water if needed). Cover and steam until cooked.\n"
            "4) Finish with soy sauce or ponzu; add green onion if you like.\n\n"
            "JP:\n"
            "1) 白菜を食べやすい大きさに切り、ホッケも切り分ける。\n"
            "2) フライパンに白菜→ホッケの順にのせ、昆布を加える。\n"
            "3) 酒（必要なら少量の水）を入れ、ふたをして蒸し焼きにする。\n"
            "4) 仕上げに醤油やポン酢で味付け。好みで青ねぎを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Steamed hokke and napa cabbage with kombu umami (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 18
        recipe.taste_profile = "Light-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("hokke", 160, "g"),
            ("napa cabbage", 180, "g"),
            ("kombu", 3, "g"),
            ("sake", 1, "tbsp"),
            ("water", 30, "ml"),          # optional
            ("soy sauce", 1, "tsp"),      # or ponzu
            ("green onion", 5, "g"),      # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Grilled Salted Hokke / ホッケの塩焼き (1 serving)
    # =========================
    def create_hokke_shioyaki_if_not_exists():
        title = "Grilled Salted Hokke / ホッケの塩焼き"

        instructions_text = (
            "EN:\n"
            "1) Pat hokke dry. Lightly sprinkle salt if needed.\n"
            "2) Grill or pan-grill on medium heat until browned and cooked through.\n"
            "3) Serve with grated daikon and lemon if you like.\n\n"
            "JP:\n"
            "1) ホッケの水気を拭き、必要なら塩を軽くふる。\n"
            "2) 中火で焼き、こんがり焼き色がついて中まで火が通るまで焼く。\n"
            "3) 好みで大根おろしやレモンを添えて食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Simple Japanese grilled salted hokke (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("hokke", 160, "g"),
            ("salt", 1, "pinch"),
            ("daikon", 60, "g"),      # grated daikon (optional)
            ("lemon", 0.25, "piece"), # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Hokke Butter Soy Sauce Yaki / ホッケのバター醤油焼き (1 serving)
    # =========================
    def create_hokke_butter_soysauce_yaki_if_not_exists():
        title = "Hokke Butter Soy Sauce Yaki / ホッケのバター醤油焼き"

        instructions_text = (
            "EN:\n"
            "1) Pat hokke dry. Lightly dust with flour if you want a crisp surface.\n"
            "2) Heat a little oil in a pan and cook hokke on both sides until done.\n"
            "3) Add butter to the pan, then drizzle soy sauce.\n"
            "4) Quickly coat the fish with the butter-soy sauce and serve.\n\n"
            "JP:\n"
            "1) ホッケの水気を拭き、好みで薄く小麦粉をまぶす。\n"
            "2) フライパンに油を少量入れて両面を焼き、火を通す。\n"
            "3) バターを入れて溶かし、醤油を回しかける。\n"
            "4) 手早く絡めて盛り付ける。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Pan-seared hokke with butter and soy sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Rich-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("hokke", 160, "g"),
            ("oil", 1, "tsp"),
            ("flour", 6, "g"),      # optional
            ("butter", 10, "g"),
            ("soy sauce", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Pork
    #Pork(Japanese Style)
    # =========================
    # Butabara Daikon Sweet-Savory Teriyaki / 豚バラ大根の甘辛照り煮 (1 serving)
    # =========================
    def create_butabara_daikon_teriyaki_if_not_exists():
        title = "Butabara Daikon Sweet-Savory Teriyaki / 豚バラ大根の甘辛照り煮"

        instructions_text = (
            "EN:\n"
            "1) Cut pork belly into ~5cm pieces. Slice daikon (about 1cm thick half-moons).\n"
            "2) Microwave daikon with cover (600W) about 2 minutes to soften.\n"
            "3) Heat sesame oil in a pan (medium). Stir-fry pork until color changes.\n"
            "4) Add daikon. Add water + sauce (soy sauce, mirin, sake, sugar, ginger).\n"
            "5) Cover and simmer on low-medium about 2–3 minutes.\n"
            "6) Remove lid, raise heat, reduce liquid until almost gone.\n"
            "7) Serve. Top with chopped green onion if you like.\n\n"
            "JP:\n"
            "1) 豚肉は5cm幅に切る。大根は1cm幅のいちょう切り（または半月切り）。\n"
            "2) 大根を耐熱容器に入れ、ラップして電子レンジ（600W）で約2分加熱。\n"
            "3) フライパンにごま油を中火で熱し、豚肉を炒めて色が変わるまで加熱。\n"
            "4) 大根を加え、水＋（A：しょうゆ・みりん・酒・砂糖・おろししょうが）を入れる。\n"
            "5) ふたをして弱めの中火で2〜3分煮る。\n"
            "6) ふたを取り、強めの中火で汁気がほぼ無くなるまで煮詰める。\n"
            "7) 器に盛り、好みで青ねぎを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止（ここが大事）
        recipe.description = "Pork belly & daikon sweet-savory teriyaki (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Sweet-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        # ここは doc のエネルギー値を採用（1人あたり 371kcal） :contentReference[oaicite:1]{index=1}
        recipe.total_calories = 371

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # docx は 2人分なので半分にしてる :contentReference[oaicite:2]{index=2}
        items = [
            ("pork belly", 75, "g"),
            ("daikon", 125, "g"),
            ("sesame oil", 0.75, "tsp"),        # 1/4 tbsp = 0.75 tsp
            ("soy sauce", 2, "tsp"),
            ("mirin", 2, "tsp"),
            ("sake", 1.5, "tsp"),               # 0.5 tbsp = 1.5 tsp
            ("sugar", 0.5, "tsp"),
            ("ginger (grated)", 0.5, "tsp"),
            ("water", 50, "ml"),
            ("spring onion greens", 0.5, "piece"),  # optional / 適宜
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Pork Belly + Eggplant + Onion Shoga-yaki / 豚バラ肉となす、玉ねぎのしょうが焼き (1 serving)
    # =========================
    def create_pork_belly_eggplant_onion_shogayaki_if_not_exists():
        title = "Pork Belly Eggplant Shoga-yaki / 豚バラ肉となす、玉ねぎのしょうが焼き"

        instructions_text = (
            "EN:\n"
            "1) Cut eggplant in half lengthwise, then slice diagonally (about 1cm). "
            "Slice onion into wedges (~1cm). Cut pork into 5–6cm pieces.\n"
            "2) Mix sauce (grated ginger + soy sauce + sake + mirin + sugar) until sugar dissolves.\n"
            "3) Heat oil on medium. Stir-fry pork. When half cooked, add eggplant and onion and cook 2–3 minutes.\n"
            "4) Add sauce, increase heat, and stir-fry until liquid is almost gone.\n"
            "5) Serve with shredded cabbage if desired.\n\n"
            "JP:\n"
            "1) なすはへたを切り、縦半分→斜め1cm幅に切る。玉ねぎは1cm幅のくし形に切る。"
            "豚肉は5〜6cm幅に切る。\n"
            "2) タレ（おろししょうが＋しょうゆ＋酒＋みりん＋砂糖）を混ぜ、砂糖が溶けるまでよく混ぜる。\n"
            "3) フライパンに油を中火で熱し、豚肉を炒める。肉の色が半分ほど変わったら、なす・玉ねぎを加え、"
            "しんなりするまで2〜3分炒める。\n"
            "4) タレをひと混ぜして加え、強火で汁気がほとんどなくなるまで炒め合わせる。\n"
            "5) 器に盛り、好みで千切りキャベツを添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（recipes.instructions は nullable=False）
        recipe.description = "Ginger stir-fry pork belly with eggplant & onion (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Sweet-Savory-Ginger"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # 元(2人分)→ 半分にして1人分
        items = [
            ("pork belly", 100, "g"),
            ("eggplant", 1, "piece"),
            ("onion", 0.25, "piece"),
            ("oil", 0.25, "tbsp"),
            ("cabbage (shredded)", 1, "serving"),  # optional

            # sauce A (half)
            ("ginger (grated)", 0.5, "clove"),
            ("soy sauce", 1, "tbsp"),
            ("sake", 1, "tbsp"),
            ("mirin", 1, "tsp"),
            ("sugar", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal ကို နောက်မှ script နဲ့တွက်မယ်ဆိုလည်း NULL မဖြစ်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Sweet & Spicy Stamina Pork Stir-fry (Pork + Garlic Chives + Onion)
    # / 豚肉とにらと玉ねぎのスタミナ甘辛炒め (1 serving)
    # =========================
    def create_pork_nira_onion_stamina_amakara_if_not_exists():
        title = "Stamina Sweet-Spicy Pork Stir-fry / 豚肉とにらと玉ねぎのスタミナ甘辛炒め"

        instructions_text = (
            "EN:\n"
            "1) Slice onion. Cut garlic chives (nira) into 4–5 cm pieces. Cut pork into bite-size pieces.\n"
            "2) Mix sauce: soy sauce + sake + mirin + sugar + grated garlic + grated ginger.\n"
            "3) Heat oil in a pan on medium. Stir-fry pork until color changes.\n"
            "4) Add onion and cook until slightly soft.\n"
            "5) Add nira, then pour sauce. Stir-fry on high heat until sauce coats well.\n\n"
            "JP:\n"
            "1) 玉ねぎは薄切り、にらは4〜5cmに切る。豚肉は食べやすい大きさに切る。\n"
            "2) タレ（しょうゆ＋酒＋みりん＋砂糖＋おろしにんにく＋おろししょうが）を混ぜる。\n"
            "3) フライパンに油を中火で熱し、豚肉を炒めて色が変わるまで火を通す。\n"
            "4) 玉ねぎを加えてしんなりするまで炒める。\n"
            "5) にらを加え、タレを回し入れて強火で手早く炒め合わせ、全体に絡める。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止（instructions は nullable=False）
        recipe.description = "Sweet-spicy stamina stir-fry of pork, nira, and onion (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Sweet-Spicy"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("pork belly", 150, "g"),
            ("garlic chives", 50, "g"),
            ("onion", 0.5, "piece"),
            ("oil", 1, "tsp"),

            # sauce
            ("soy sauce", 1, "tbsp"),
            ("sake", 1, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("garlic (grated)", 0.5, "tsp"),
            ("ginger (grated)", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal ကို နောက်မှ script နဲ့တွက်မယ်ဆိုလည်း NULL မဖြစ်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Komatsuna & Pork Stir-fry / 小松菜と豚こま肉の炒め物 (1 serving)
    # =========================
    def create_komatsuna_pork_stirfry_if_not_exists():
        title = "Komatsuna & Pork Stir-fry / 小松菜と豚こま肉の炒め物"

        instructions_text = (
            "EN:\n"
            "1) Cut komatsuna into 4–5 cm pieces. Slice onion if using.\n"
            "2) Heat oil in a pan. Stir-fry pork until color changes.\n"
            "3) Add komatsuna stems first, then leaves. Stir-fry quickly.\n"
            "4) Season with soy sauce + mirin + sake (and a little garlic if you like).\n"
            "5) Stir-fry until sauce coats and serve.\n\n"
            "JP:\n"
            "1) 小松菜は4〜5cmに切る（茎と葉を分けると炒めやすい）。\n"
            "2) フライパンに油を熱し、豚こま肉を色が変わるまで炒める。\n"
            "3) 小松菜の茎→葉の順に加えて手早く炒める。\n"
            "4) しょうゆ＋みりん＋酒（好みでにんにく少々）で味付け。\n"
            "5) 全体に絡めて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Quick stir-fry of komatsuna and pork (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        # kcal လွဲမသွားအောင် key ကို ရိုးရိုးထား (master ထဲနာမည်နဲ့ ကိုက်အောင်)
        items = [
            ("pork", 150, "g"),          # မင်း master ထဲ "pork" မရှိရင် "pork belly" သုံး
            ("komatsuna", 120, "g"),
            ("oil", 1, "tsp"),

            # seasoning
            ("soy sauce", 1, "tbsp"),
            ("mirin", 1, "tsp"),
            ("sake", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal ကို နောက်မှ script နဲ့တွက်မယ်ဆိုလည်း NULL မဖြစ်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Chen Mapo Tofu / 陳麻婆豆腐 (1 serving)
    # =========================
    def create_chen_mapo_tofu_if_not_exists():
        title = "Chen Mapo Tofu / 陳麻婆豆腐"

        instructions_text = (
            "EN:\n"
            "1) Cut tofu into cubes. Mince garlic/ginger and chop green onion.\n"
            "2) Heat oil in a pan. Stir-fry ground pork until browned.\n"
            "3) Add doubanjiang and stir-fry until fragrant. Add garlic and ginger.\n"
            "4) Pour in chicken stock/water. Add tofu and simmer gently.\n"
            "5) Add soy sauce and a little sugar. Thicken with starch slurry.\n"
            "6) Finish with Sichuan pepper (sansho/huajiao) and chili oil if desired.\n\n"
            "JP:\n"
            "1) 豆腐を角切りにする。にんにく・生姜はみじん切り、ねぎは小口切り。\n"
            "2) フライパンに油を熱し、豚ひき肉を炒めて香ばしくする。\n"
            "3) 豆板醤を加えて香りが立つまで炒め、にんにく・生姜も入れる。\n"
            "4) スープ（または水）を注ぎ、豆腐を入れて弱火で煮る。\n"
            "5) しょうゆ＋少量の砂糖で調味し、水溶き片栗粉でとろみをつける。\n"
            "6) 仕上げに花椒（山椒）やラー油をかけて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Authentic Chen-style Mapo Tofu (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Spicy-Numbing"
        recipe.cuisine_type = "Chinese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("firm tofu", 300, "g"),
            ("ground pork", 120, "g"),
            ("oil", 1, "tbsp"),
            ("doubanjiang", 1, "tbsp"),
            ("garlic", 1, "clove"),
            ("ginger", 5, "g"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("chicken stock", 120, "ml"),  # or water
            ("katakuriko", 1, "tsp"),      # starch slurry
            ("green onion", 10, "g"),
            ("chili oil", 1, "tsp"),       # optional
            ("sichuan pepper", 0.25, "tsp")# optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal ကို နောက်မှ script နဲ့တွက်မယ်ဆိုလည်း NULL မဖြစ်အောင်
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Spicy Pork Belly & Daikon Japchae / 豚バラ大根の旨辛チャプチェ (1 serving)
    # =========================
    def create_porkbelly_daikon_umakara_japchae_if_not_exists():
        title = "Spicy Pork Belly & Daikon Japchae / 豚バラ大根の旨辛チャプチェ"

        instructions_text = (
            "EN:\n"
            "1) Soak glass noodles in warm water until soft, then drain.\n"
            "2) Slice daikon into thin matchsticks. Slice onion/pepper if using.\n"
            "3) Cut pork belly into bite-size pieces.\n"
            "4) Mix sauce: soy sauce + sugar + gochujang + garlic + sesame oil.\n"
            "5) Heat oil, stir-fry pork. Add daikon and stir-fry until slightly tender.\n"
            "6) Add noodles and sauce, stir-fry until well coated.\n"
            "7) Finish with sesame seeds and green onion.\n\n"
            "JP:\n"
            "1) 春雨をぬるま湯で戻し、水気を切る。\n"
            "2) 大根は細切り（千切り）にし、玉ねぎ等も好みで切る。\n"
            "3) 豚バラ肉は食べやすい大きさに切る。\n"
            "4) タレ（しょうゆ＋砂糖＋コチュジャン＋にんにく＋ごま油）を混ぜる。\n"
            "5) 油で豚肉を炒め、次に大根を加えて少ししんなりするまで炒める。\n"
            "6) 春雨とタレを加え、全体に絡むまで炒め合わせる。\n"
            "7) 仕上げに白ごま・青ねぎを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Umakara (savory-spicy) japchae with pork belly and daikon (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 20
        recipe.taste_profile = "Savory-Spicy"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("glass noodles", 60, "g"),      # 春雨(乾)
            ("pork belly", 120, "g"),
            ("daikon", 180, "g"),
            ("onion", 0.25, "piece"),        # optional
            ("oil", 1, "tsp"),

            # sauce
            ("soy sauce", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("gochujang", 1, "tsp"),
            ("garlic (grated)", 0.5, "tsp"),
            ("sesame oil", 1, "tsp"),

            # finish
            ("sesame seeds", 1, "tsp"),
            ("green onion", 5, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Kale & Pork Chanpuru / ケールと豚肉のチャンプル (1 serving)
    # =========================
    def create_kale_pork_chanpuru_if_not_exists():
        title = "Kale & Pork Chanpuru / ケールと豚肉のチャンプル"

        instructions_text = (
            "EN:\n"
            "1) Cut kale into bite-size pieces. Slice onion if using.\n"
            "2) Beat egg with a pinch of salt.\n"
            "3) Heat oil in a pan. Stir-fry pork until color changes.\n"
            "4) Add kale (and onion) and stir-fry until just tender.\n"
            "5) Add soy sauce (or mentsuyu) and a little salt & pepper.\n"
            "6) Push ingredients aside, pour egg, lightly scramble, then mix everything together.\n\n"
            "JP:\n"
            "1) ケールは食べやすい大きさに切る（好みで玉ねぎも薄切り）。\n"
            "2) 卵を溶き、塩少々を混ぜる。\n"
            "3) フライパンに油を熱し、豚肉を色が変わるまで炒める。\n"
            "4) ケール（＋玉ねぎ）を加え、さっと炒めてしんなりさせる。\n"
            "5) しょうゆ（またはめんつゆ）＋塩こしょうで調味する。\n"
            "6) 具を端に寄せ、卵を流し入れて軽く炒り、全体と混ぜ合わせる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Okinawan-style stir-fry (chanpuru) with kale and pork (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("kale", 120, "g"),
            ("pork", 150, "g"),          # master မကိုက်ရင် "pork belly" သုံး
            ("egg", 1, "piece"),
            ("oil", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("salt", 1, "pinch"),
            ("black pepper", 1, "pinch"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Pork(Korea Style)
    # =========================
    # Pork Belly + Eggplant + Onion Ginger Stir-fry
    # 豚バラ肉となす、玉ねぎのしょうが焼き (1 serving)
    # =========================
    def create_pork_eggplant_ginger_yaki_if_not_exists():
        title = "Pork Belly, Eggplant & Onion Ginger Stir-fry / 豚バラ肉となす、玉ねぎのしょうが焼き"

        instructions_text = (
            "EN:\n"
            "1) Cut eggplant into 1cm diagonal slices, slice onion into 1cm wedges, cut pork into 5–6cm pieces. "
            "Mix sauce (A) until sugar dissolves.\n"
            "2) Heat oil in a pan (medium heat). Add pork and stir-fry. When pork is half cooked, add eggplant and onion, "
            "stir-fry 2–3 minutes until softened.\n"
            "3) Add (A), increase to high heat, stir-fry until almost no liquid remains. Serve with shredded cabbage.\n\n"
            "JP:\n"
            "1) なすはへたを切り、縦半分→斜め1cmに切る。玉ねぎは1cm幅のくし形。豚肉は5～6cm。"
            "（A）を混ぜ、砂糖が溶けるまでよく混ぜる。\n"
            "2) フライパンに油を中火で熱し豚肉を炒める。肉の色が半分ほど変わったら、なす・玉ねぎを加え、"
            "しんなりするまで2～3分炒める。\n"
            "3) （A）を加えて強火にし、汁気がほとんどなくなるまで炒め合わせる。器に盛り、キャベツを添える。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止 + base info
        recipe.description = "Ginger-yaki style pork belly with eggplant & onion (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10  # doc: 10分 :contentReference[oaicite:2]{index=2}
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # doc is 2 servings -> we divide by 2 :contentReference[oaicite:3]{index=3}
        items = [
            ("pork belly", 100, "g"),   # 200g /2
            ("eggplant", 1, "piece"),                 # 2 /2
            ("onion", 0.25, "tbsp"),                 # 1/2 /2
            ("salad oil", 0.25, "tbsp"),              # 大さじ1/2 /2
            ("cabbage (shredded)", 1, "serving"),     # 適宜 (serve)

            # (A) sauce - 2 servings -> /2
            ("ginger (grated)", 0.5, "clove"),        # 1かけ /2
            ("soy sauce", 1, "tbsp"),                 # 大さじ2 /2
            ("sake", 1, "tbsp"),                      # 大さじ2 /2
            ("mirin", 1, "tsp"),                      # 小さじ2 /2
            ("sugar", 1, "tsp"),                      # 小さじ2 /2
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        #  kcal: doc says 1人あたり 484kcal (per serving) :contentReference[oaicite:4]{index=4}
        # (မင်းက kcal ကို calculation နဲ့ပဲသွင်းချင်ရင် ဒီလိုင်းကို comment လုပ်လို့ရ)
        recipe.total_calories = 484

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean-style Lettuce Wraps with Shio-Koji Pork
    # / 塩麹豚肉の韓国風レタス巻き (1 serving)
    # =========================
    def create_shiokoji_pork_korean_lettuce_wrap_if_not_exists():
        title = "Shio-Koji Pork Korean Lettuce Wrap / 塩麹豚肉の韓国風レタス巻き"

        instructions_text = (
            "EN:\n"
            "1) Marinate pork with shio-koji for 30 min (or longer if possible).\n"
            "2) Slice onion/garlic if using. Prepare lettuce leaves.\n"
            "3) Heat oil in a pan. Stir-fry pork until cooked through.\n"
            "4) Add gochujang + soy sauce + sesame oil (and a little sugar) to make it Korean-style.\n"
            "5) Put pork on lettuce, add kimchi/green onion if you like, and wrap to eat.\n\n"
            "JP:\n"
            "1) 豚肉に塩麹をもみ込み、30分ほど置く（可能なら長めに）。\n"
            "2) 好みで玉ねぎ・にんにくを準備。レタスは洗って水気を切る。\n"
            "3) フライパンに油を熱し、豚肉を炒めて中まで火を通す。\n"
            "4) コチュジャン＋しょうゆ＋ごま油（好みで砂糖少々）で韓国風の味付けにする。\n"
            "5) レタスに豚肉をのせ、好みでキムチやねぎを加えて巻いて食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Korean-style lettuce wraps with shio-koji marinated pork (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("pork", 160, "g"),              # kcal auto-calc ကိစ္စရှိရင် "pork belly" သုံး
            ("shio koji", 1, "tbsp"),
            ("lettuce", 6, "leaf"),
            ("oil", 1, "tsp"),

            # korean seasoning
            ("gochujang", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sesame oil", 1, "tsp"),
            ("sugar", 0.5, "tsp"),

            # optional toppings
            ("kimchi", 30, "g"),
            ("green onion", 5, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean Kimchi Fried Rice (Egg + Ground Meat + Komatsuna)
    # / 卵ひき肉小松菜韓国風キムチ炒飯 (1 serving)
    # =========================
    def create_korean_kimchi_fried_rice_egg_groundmeat_komatsuna_if_not_exists():
        title = "Korean Kimchi Fried Rice / 卵ひき肉小松菜韓国風キムチ炒飯"

        instructions_text = (
            "EN:\n"
            "1) Chop kimchi. Cut komatsuna into 1–2 cm pieces. Beat egg.\n"
            "2) Heat oil in a pan. Scramble egg lightly and set aside.\n"
            "3) Add a little oil, stir-fry ground meat until cooked.\n"
            "4) Add kimchi and komatsuna stems first, then leaves. Stir-fry.\n"
            "5) Add rice and season with gochujang + soy sauce (and a little sugar if needed).\n"
            "6) Return egg, toss well, finish with sesame oil and sesame seeds.\n\n"
            "JP:\n"
            "1) キムチを刻み、小松菜は1〜2cmに切る。卵は溶く。\n"
            "2) フライパンに油を熱し、卵をさっと炒り、いったん取り出す。\n"
            "3) 追加で油を少量入れ、ひき肉を炒めて火を通す。\n"
            "4) キムチと小松菜（茎→葉の順）を加えて炒める。\n"
            "5) ご飯を入れ、コチュジャン＋しょうゆ（好みで砂糖少々）で味付けして炒め合わせる。\n"
            "6) 卵を戻し入れ、仕上げにごま油・白ごまを加えて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Kimchi fried rice with egg, ground meat, and komatsuna (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Spicy-Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("cooked rice (serving)", 1, "serving"),
            ("ground pork", 100, "g"),     # သို့: ground chicken
            ("egg", 1, "piece"),
            ("komatsuna", 80, "g"),
            ("kimchi", 60, "g"),
            ("oil", 1, "tsp"),

            # seasoning
            ("gochujang", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sesame oil", 1, "tsp"),
            ("sesame seeds", 1, "tsp"),
            ("green onion", 5, "g"),      # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Authentic Korean Bossam / 本場韓国の味！ポッサム (1 serving)
    # =========================
    def create_korean_bossam_if_not_exists():
        title = "Authentic Korean Bossam / 本場韓国の味！ポッサム"

        instructions_text = (
            "EN:\n"
            "1) Put pork belly in a pot with water, garlic, ginger, green onion, and (optional) miso/coffee/tea bag.\n"
            "2) Bring to boil, skim foam, then simmer until tender (about 40–60 min).\n"
            "3) Rest meat, then slice.\n"
            "4) Serve with lettuce, kimchi, and ssamjang (or miso+gochujang mix). Wrap and eat.\n\n"
            "JP:\n"
            "1) 鍋に豚バラ肉と水、にんにく・しょうが・長ねぎ（好みで味噌/コーヒー/お茶パック）を入れる。\n"
            "2) 沸騰したらアクを取り、弱火でやわらかくなるまで40〜60分煮る。\n"
            "3) 肉を少し休ませてから薄切りにする。\n"
            "4) レタス・キムチ・サムジャン（または味噌＋コチュジャン）と一緒に包んで食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Authentic Korean boiled pork wraps (Bossam) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 60
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("pork belly", 220, "g"),
            ("garlic", 2, "clove"),
            ("ginger", 10, "g"),
            ("green onion", 10, "g"),
            ("water", 600, "ml"),

            # serve
            ("lettuce", 80, "g"),
            ("kimchi", 60, "g"),

            # ssamjang (simple)
            ("gochujang", 1, "tbsp"),
            ("miso", 1, "tsp"),
            ("sesame oil", 1, "tsp"),
            ("sugar", 0.5, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean Pork Kimchi Stir-fry on Tofu / 韓国豚肉キムチ炒め豆腐のせ (1 serving)
    # =========================
    def create_korean_pork_kimchi_stirfry_tofu_if_not_exists():
        title = "Korean Pork Kimchi Stir-fry on Tofu / 韓国豚肉キムチ炒め豆腐のせ"

        instructions_text = (
            "EN:\n"
            "1) Drain tofu well (optional: warm it briefly in hot water).\n"
            "2) Slice pork and onion (if using). Chop kimchi.\n"
            "3) Heat oil in a pan. Stir-fry pork until color changes.\n"
            "4) Add kimchi and onion, stir-fry. Season with gochujang + soy sauce + a little sugar.\n"
            "5) Put tofu on a plate and top with the pork-kimchi stir-fry. Finish with sesame oil and green onion.\n\n"
            "JP:\n"
            "1) 豆腐は水切りする（好みで温めてもOK）。\n"
            "2) 豚肉・玉ねぎ（好み）を切り、キムチを刻む。\n"
            "3) フライパンに油を熱し、豚肉を炒めて色が変わるまで火を通す。\n"
            "4) キムチと玉ねぎを加えて炒め、コチュジャン＋しょうゆ＋砂糖少々で味付け。\n"
            "5) 皿に豆腐を盛り、その上に炒め物をのせる。仕上げにごま油・ねぎを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Pork kimchi stir-fry served over tofu (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Spicy-Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("firm tofu", 250, "g"),
            ("pork belly", 140, "g"),   # or pork
            ("kimchi", 80, "g"),
            ("onion", 0.25, "piece"),   # optional
            ("oil", 1, "tsp"),

            # seasoning
            ("gochujang", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("sesame oil", 1, "tsp"),

            # finish
            ("green onion", 5, "g"),
            ("sesame seeds", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean-style Braised Stir-fry (Bamboo Shoots & Pork)
    # / たけのこと豚肉の韓国風炒め煮 (1 serving)
    # =========================
    def create_takenoko_pork_korean_stir_braise_if_not_exists():
        title = "Korean Bamboo Shoots & Pork Stir-Braise / たけのこと豚肉の韓国風炒め煮"

        instructions_text = (
            "EN:\n"
            "1) Slice bamboo shoots. Slice pork and onion (if using).\n"
            "2) Mix sauce: soy sauce + gochujang + sugar + garlic + sesame oil + a little water/stock.\n"
            "3) Heat oil in a pan. Stir-fry pork until half cooked.\n"
            "4) Add bamboo shoots (and onion) and stir-fry.\n"
            "5) Pour sauce, cover and simmer until flavors soak in and liquid reduces.\n"
            "6) Finish with sesame seeds and green onion.\n\n"
            "JP:\n"
            "1) たけのこは食べやすく切る。豚肉（好みで玉ねぎ）も切る。\n"
            "2) タレ（しょうゆ＋コチュジャン＋砂糖＋にんにく＋ごま油＋水/だし少々）を混ぜる。\n"
            "3) フライパンに油を熱し、豚肉を半分ほど火が通るまで炒める。\n"
            "4) たけのこ（＋玉ねぎ）を加えて炒める。\n"
            "5) タレを入れてふたをし、煮絡めて汁気をとばす。\n"
            "6) 白ごま・ねぎを散らして完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Korean-style stir-braised bamboo shoots with pork (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 18
        recipe.taste_profile = "Savory-Spicy"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("bamboo shoots", 180, "g"),
            ("pork", 150, "g"),              # kcal လွဲရင် "pork belly" သုံး
            ("onion", 0.25, "piece"),        # optional
            ("oil", 1, "tsp"),

            # sauce
            ("soy sauce", 1, "tbsp"),
            ("gochujang", 1, "tsp"),
            ("sugar", 1, "tsp"),
            ("garlic (grated)", 0.5, "tsp"),
            ("sesame oil", 1, "tsp"),
            ("water", 50, "ml"),

            # finish
            ("sesame seeds", 1, "tsp"),
            ("green onion", 5, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean-style Miso Pork Stir-fry / 豚こま肉の味噌焼き韓国風 (1 serving)
    # =========================
    def create_korean_miso_pork_stirfry_if_not_exists():
        title = "Korean Miso Pork Stir-fry / 豚こま肉の味噌焼き韓国風"

        instructions_text = (
            "EN:\n"
            "1) Mix sauce: miso + gochujang + soy sauce + sugar + garlic + sesame oil.\n"
            "2) Heat oil in a pan. Stir-fry pork until color changes.\n"
            "3) Add onion/cabbage if using and stir-fry.\n"
            "4) Add sauce and stir-fry until well coated.\n"
            "5) Serve with rice or lettuce wraps.\n\n"
            "JP:\n"
            "1) タレ（味噌＋コチュジャン＋しょうゆ＋砂糖＋にんにく＋ごま油）を混ぜる。\n"
            "2) フライパンに油を熱し、豚こま肉を色が変わるまで炒める。\n"
            "3) 好みで玉ねぎ/キャベツを加えて炒める。\n"
            "4) タレを入れて全体に絡めながら炒める。\n"
            "5) ご飯にのせるか、レタスで包んで食べる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Korean-style miso flavored pork stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Savory-Spicy"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("pork", 160, "g"),            # kcal လွဲရင် "pork belly" သုံး
            ("oil", 1, "tsp"),

            # optional veg
            ("onion", 0.25, "piece"),
            ("cabbage", 80, "g"),

            # sauce
            ("miso", 1, "tbsp"),
            ("gochujang", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),
            ("garlic (grated)", 0.5, "tsp"),
            ("sesame oil", 1, "tsp"),

            # finish
            ("sesame seeds", 1, "tsp"),
            ("green onion", 5, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Korean-style Pork Belly Rice Bowl / 韓国風✨豚バラ丼 (1 serving)
    # =========================
    def create_korean_pork_belly_don_if_not_exists():
        title = "Korean Pork Belly Donburi / 韓国風✨豚バラ丼"

        instructions_text = (
            "EN:\n"
            "1) Slice pork belly and onion. Prepare warm rice.\n"
            "2) Mix sauce: gochujang + soy sauce + sugar + garlic + sesame oil + a little water.\n"
            "3) Heat oil in a pan. Stir-fry pork until browned.\n"
            "4) Add onion and stir-fry until softened.\n"
            "5) Pour sauce and cook until glossy and reduced.\n"
            "6) Serve over rice. Top with green onion, sesame seeds, and a fried egg if desired.\n\n"
            "JP:\n"
            "1) 豚バラ肉と玉ねぎを切り、ご飯を温めておく。\n"
            "2) タレ（コチュジャン＋しょうゆ＋砂糖＋にんにく＋ごま油＋水少々）を混ぜる。\n"
            "3) フライパンに油を熱し、豚バラをこんがりするまで炒める。\n"
            "4) 玉ねぎを加えてしんなりするまで炒める。\n"
            "5) タレを入れて照りが出るまで煮絡める。\n"
            "6) ご飯にのせ、ねぎ・白ごま（好みで目玉焼き）をトッピングする。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Korean-style pork belly rice bowl (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Sweet-Spicy"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("pork belly", 160, "g"),
            ("onion", 0.25, "piece"),
            ("oil", 1, "tsp"),

            # sauce
            ("gochujang", 1, "tbsp"),
            ("soy sauce", 1, "tsp"),
            ("sugar", 1, "tsp"),
            ("garlic (grated)", 0.5, "tsp"),
            ("sesame oil", 1, "tsp"),
            ("water", 30, "ml"),

            # serve
            ("cooked rice (serving)", 1, "serving"),
            ("green onion", 5, "g"),
            ("sesame seeds", 1, "tsp"),
            ("egg", 1, "piece"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")
    #Soup
    # =========================
    # Onion & Wakame Miso Soup / 玉ねぎとわかめの味噌汁 (1 serving)
    # =========================
    def create_onion_wakame_miso_soup_if_not_exists():
        title = "Onion & Wakame Miso Soup / 玉ねぎとわかめの味噌汁"

        instructions_text = (
            "EN:\n"
            "1) Slice onion thinly.\n"
            "2) Bring water + dashi to a boil. Add onion and simmer about 2 minutes until soft.\n"
            "3) Turn off heat, dissolve miso. Add wakame.\n"
            "4) Heat again until just before boiling (do not boil strongly).\n\n"
            "JP:\n"
            "1) 玉ねぎは薄切りにする。\n"
            "2) 鍋に水＋和風顆粒だしを入れて煮立たせ、玉ねぎを加えて弱火で約2分煮る。\n"
            "3) 火を止めてみそを溶き入れ、わかめを加える。\n"
            "4) 中火で沸騰直前まで温める（強く沸騰させない）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止：exists ဖြစ်နေသေးလည်း အမြဲ set လုပ်
        recipe.description = "Simple miso soup with onion and wakame (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 7
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        # Doc is 2 servings: onion 100g, wakame 1 tsp, dashi 1/3 tsp, miso 2 tbsp, water 400cc :contentReference[oaicite:1]{index=1}
        # => 1 serving = half
        items = [
            ("onion", 50, "g"),
            ("wakame", 1, "tsp"),
            ("dashi powder", 0.4, "tsp"),
            ("miso", 18, "tbsp"),
            ("water", 200, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # kcal ကို သင့် system က calculate script နဲ့တွက်မယ်ဆို 0 မထားချင်ရင် NULL防止
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Seared Salmon & Daikon Miso Soup / あぶり鮭と大根のみそ汁 (1 serving)
    # =========================
    def create_aburi_sake_daikon_miso_soup_if_not_exists():
        title = "Seared Salmon & Daikon Miso Soup / あぶり鮭と大根のみそ汁"

        instructions_text = (
            "EN:\n"
            "1) Slice daikon thinly (or into small half-moons). Cut salmon into bite-size pieces.\n"
            "2) Add water + dashi to a pot and bring to a simmer.\n"
            "3) Add daikon and simmer until soft.\n"
            "4) In a pan, quickly sear salmon (lightly browned). Add to the soup.\n"
            "5) Turn off heat, dissolve miso. Do not boil strongly.\n"
            "6) Warm to just before boiling and serve (add green onion if you like).\n\n"
            "JP:\n"
            "1) 大根は薄切り（または半月切り）。鮭は食べやすく切る。\n"
            "2) 鍋に水＋だしを入れて温め、煮立つ直前まで加熱する。\n"
            "3) 大根を入れてやわらかくなるまで煮る。\n"
            "4) フライパンで鮭をさっと焼き色がつく程度に炙り、鍋に加える。\n"
            "5) 火を止めて味噌を溶き入れる（強く沸騰させない）。\n"
            "6) 沸騰直前まで温めて器に盛る（好みでねぎ）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止 (instructions nullable=False だから必須)
        recipe.description = "Miso soup with seared salmon and daikon (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("salmon", 80, "g"),
            ("daikon", 80, "g"),
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("water", 250, "ml"),
            ("green onion", 5, "g"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        # NULL防止 (kcal ကို နောက်မှ calculate လုပ်ချင်ရင် 0 ထား)
        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Cabbage & Egg Miso Soup / キャベツと卵のみそ汁 (1 serving)
    # =========================
    def create_cabbage_egg_miso_soup_if_not_exists():
        title = "Cabbage & Egg Miso Soup / キャベツと卵のみそ汁"

        instructions_text = (
            "EN:\n"
            "1) Cut cabbage into bite-size pieces. Beat egg lightly.\n"
            "2) Bring water + dashi to a simmer. Add cabbage and cook until tender.\n"
            "3) Turn off heat and dissolve miso.\n"
            "4) Bring to just before boiling, then pour in egg slowly while stirring gently.\n"
            "5) Stop heat once egg sets. Serve.\n\n"
            "JP:\n"
            "1) キャベツは食べやすく切り、卵は溶いておく。\n"
            "2) 鍋に水＋だしを入れて温め、キャベツを入れてやわらかくなるまで煮る。\n"
            "3) 火を止めて味噌を溶き入れる。\n"
            "4) 再び沸騰直前まで温め、溶き卵を細く流し入れてふんわり固める。\n"
            "5) 卵が固まったら火を止めて器に盛る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Miso soup with cabbage and egg (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("cabbage", 80, "g"),
            ("egg", 1, "piece"),
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("water", 250, "ml"),
            ("green onion", 5, "g"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Nameko Miso Soup / なめこの味噌汁 (1 serving)
    # =========================
    def create_nameko_miso_soup_if_not_exists():
        title = "Nameko Miso Soup / なめこの味噌汁"

        instructions_text = (
            "EN:\n"
            "1) Rinse nameko mushrooms lightly (optional). Slice tofu/green onion if using.\n"
            "2) Bring water + dashi to a simmer.\n"
            "3) Add nameko (and tofu) and cook briefly.\n"
            "4) Turn off heat and dissolve miso.\n"
            "5) Warm to just before boiling (do not boil strongly). Add green onion and serve.\n\n"
            "JP:\n"
            "1) なめこはさっと洗う（好み）。豆腐やねぎは切る。\n"
            "2) 鍋に水＋だしを入れて温め、煮立つ直前まで加熱する。\n"
            "3) なめこ（＋豆腐）を入れてさっと煮る。\n"
            "4) 火を止めて味噌を溶き入れる。\n"
            "5) 沸騰直前まで温め、ねぎを入れて完成（強く沸騰させない）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Simple Japanese nameko miso soup (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 8
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("nameko", 60, "g"),
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("water", 250, "ml"),
            ("green onion", 5, "g"),     # optional
            ("firm tofu", 80, "g"),      # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Tofu & Aburaage Miso Soup / 豆腐と油揚げの味噌汁 (1 serving)
    # =========================
    def create_tofu_aburaage_miso_soup_if_not_exists():
        title = "Tofu & Aburaage Miso Soup / 豆腐と油揚げの味噌汁"

        instructions_text = (
            "EN:\n"
            "1) Cut tofu into cubes. Cut aburaage into thin strips (optional: pour hot water to remove excess oil).\n"
            "2) Bring water + dashi to a simmer.\n"
            "3) Add tofu and aburaage and heat gently.\n"
            "4) Turn off heat and dissolve miso.\n"
            "5) Warm to just before boiling (do not boil strongly). Add green onion and serve.\n\n"
            "JP:\n"
            "1) 豆腐は角切り。油揚げは細切り（好みで熱湯をかけて油抜き）。\n"
            "2) 鍋に水＋だしを入れて温め、煮立つ直前まで加熱する。\n"
            "3) 豆腐と油揚げを入れて温める。\n"
            "4) 火を止めて味噌を溶き入れる。\n"
            "5) 沸騰直前まで温め、ねぎを散らして完成（強く沸騰させない）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Miso soup with tofu and aburaage (fried tofu) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("firm tofu", 120, "g"),
            ("aburaage", 25, "g"),        # fried tofu
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("water", 250, "ml"),
            ("green onion", 5, "g"),      # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Eggplant & Onion Miso Soup / なすと玉ねぎのみそ汁 (1 serving)
    # =========================
    def create_eggplant_onion_miso_soup_if_not_exists():
        title = "Eggplant & Onion Miso Soup / なすと玉ねぎのみそ汁"

        instructions_text = (
            "EN:\n"
            "1) Slice eggplant into half-moons. Slice onion thinly.\n"
            "2) Heat a small amount of oil in a pot and lightly sauté eggplant (optional, for better flavor).\n"
            "3) Add water + dashi and bring to a simmer.\n"
            "4) Add onion and simmer until softened.\n"
            "5) Turn off heat and dissolve miso.\n"
            "6) Warm to just before boiling (do not boil strongly). Serve.\n\n"
            "JP:\n"
            "1) なすは半月切り、玉ねぎは薄切りにする。\n"
            "2) 鍋に少量の油を熱し、なすを軽く炒める（好み・コクが出る）。\n"
            "3) 水＋だしを加えて温め、煮立つ直前まで加熱する。\n"
            "4) 玉ねぎを入れてやわらかくなるまで煮る。\n"
            "5) 火を止めて味噌を溶き入れる。\n"
            "6) 沸騰直前まで温めて完成（強く沸騰させない）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Miso soup with eggplant and onion (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("eggplant", 80, "g"),
            ("onion", 50, "g"),
            ("oil", 0.5, "tsp"),          # optional sauté
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("water", 250, "ml"),
            ("green onion", 5, "g"),      # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Bean Sprouts & Egg Miso Soup / もやしと卵の味噌汁 (1 serving)
    # =========================
    def create_moyashi_egg_miso_soup_if_not_exists():
        title = "Bean Sprouts & Egg Miso Soup / もやしと卵の味噌汁"

        instructions_text = (
            "EN:\n"
            "1) Rinse bean sprouts. Beat egg lightly.\n"
            "2) Bring water + dashi to a simmer.\n"
            "3) Add bean sprouts and cook briefly (they cook fast).\n"
            "4) Turn off heat and dissolve miso.\n"
            "5) Warm to just before boiling, then pour in egg slowly while stirring gently.\n"
            "6) Stop heat once egg sets. Serve.\n\n"
            "JP:\n"
            "1) もやしはさっと洗い、卵は溶いておく。\n"
            "2) 鍋に水＋だしを入れて温め、煮立つ直前まで加熱する。\n"
            "3) もやしを入れてさっと火を通す（すぐ火が通る）。\n"
            "4) 火を止めて味噌を溶き入れる。\n"
            "5) 再び沸騰直前まで温め、溶き卵を細く流し入れてふんわり固める。\n"
            "6) 卵が固まったら火を止めて器に盛る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Miso soup with bean sprouts and egg (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 8
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("bean sprouts", 80, "g"),
            ("egg", 1, "piece"),
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("water", 250, "ml"),
            ("green onion", 5, "g"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Chicken Thigh & Veggie Hearty Soup / 鶏もも肉と野菜の具だくさんスープ (1 serving)
    # =========================
    def create_chicken_thigh_veggie_hearty_soup_if_not_exists():
        title = "Chicken Thigh & Veggie Hearty Soup / 鶏もも肉と野菜の具だくさんスープ"

        instructions_text = (
            "EN:\n"
            "1) Cut chicken and vegetables into bite-size pieces.\n"
            "2) Heat a little oil in a pot, lightly sauté chicken until the surface turns white.\n"
            "3) Add vegetables, then add water (or stock). Bring to a simmer.\n"
            "4) Skim foam, season with salt/pepper, and simmer until chicken and veggies are tender.\n"
            "5) Finish with soy sauce (optional). Serve hot.\n\n"
            "JP:\n"
            "1) 鶏もも肉と野菜を食べやすく切る。\n"
            "2) 鍋に少量の油を熱し、鶏肉の表面が白くなるまで炒める。\n"
            "3) 野菜を加え、水（またはスープ）を入れて煮立つ直前まで加熱する。\n"
            "4) アクを取り、塩こしょうで味を調え、具材がやわらかくなるまで煮る。\n"
            "5) 仕上げにしょうゆ少々（好み）。温かいうちにいただく。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Hearty chicken thigh soup with lots of vegetables (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("chicken thigh", 180, "g"),
            ("onion", 0.25, "piece"),
            ("carrot", 0.5, "piece"),
            ("potato", 0.5, "piece"),
            ("cabbage", 80, "g"),
            ("oil", 1, "tsp"),
            ("salt", 0.25, "tsp"),
            ("black pepper", 0.25, "tsp"),
            ("soy sauce", 1, "tsp"),     # optional
            ("water", 400, "ml"),
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Tonjiru (Pork Miso Soup) / 豚汁 (1 serving)
    # =========================
    def create_tonjiru_if_not_exists():
        title = "Tonjiru (Pork Miso Soup) / 豚汁"

        instructions_text = (
            "EN:\n"
            "1) Slice pork and vegetables (daikon, carrot, onion). Cut tofu/konnyaku if using.\n"
            "2) Heat a little oil in a pot, stir-fry pork until color changes.\n"
            "3) Add vegetables and stir-fry briefly.\n"
            "4) Add water + dashi and simmer until vegetables are tender. Skim foam.\n"
            "5) Turn off heat and dissolve miso.\n"
            "6) Warm to just before boiling (do not boil strongly). Add green onion and serve.\n\n"
            "JP:\n"
            "1) 豚肉と野菜（大根・にんじん・玉ねぎ）を切る。豆腐/こんにゃくは食べやすく切る。\n"
            "2) 鍋に少量の油を熱し、豚肉を色が変わるまで炒める。\n"
            "3) 野菜を加えてさっと炒める。\n"
            "4) 水＋だしを入れて煮込み、アクを取って野菜がやわらかくなるまで煮る。\n"
            "5) 火を止めて味噌を溶き入れる。\n"
            "6) 沸騰直前まで温め、ねぎを散らして完成（強く沸騰させない）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Classic Japanese tonjiru (pork miso soup) (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("pork belly", 80, "g"),
            ("daikon", 80, "g"),
            ("carrot", 0.5, "piece"),
            ("onion", 0.25, "piece"),
            ("konnyaku", 60, "g"),      # optional
            ("firm tofu", 80, "g"),     # optional
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("oil", 1, "tsp"),
            ("water", 450, "ml"),
            ("green onion", 5, "g"),    # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Tomato Tonjiru (Pork Miso Soup with Tomato) / トマト豚汁 (1 serving)
    # =========================
    def create_tomato_tonjiru_if_not_exists():
        title = "Tomato Tonjiru / トマト豚汁"

        instructions_text = (
            "EN:\n"
            "1) Slice pork and vegetables (daikon, carrot, onion). Cut tomato into wedges.\n"
            "2) Heat a little oil in a pot, stir-fry pork until color changes.\n"
            "3) Add vegetables and stir-fry briefly.\n"
            "4) Add water + dashi and simmer until vegetables are tender. Skim foam.\n"
            "5) Add tomato and simmer 1–2 minutes.\n"
            "6) Turn off heat and dissolve miso.\n"
            "7) Warm to just before boiling (do not boil strongly). Serve.\n\n"
            "JP:\n"
            "1) 豚肉と野菜（大根・にんじん・玉ねぎ）を切り、トマトはくし切り。\n"
            "2) 鍋に少量の油を熱し、豚肉を色が変わるまで炒める。\n"
            "3) 野菜を加えてさっと炒める。\n"
            "4) 水＋だしを入れて煮込み、アクを取って野菜がやわらかくなるまで煮る。\n"
            "5) トマトを加えて1〜2分さっと煮る。\n"
            "6) 火を止めて味噌を溶き入れる。\n"
            "7) 沸騰直前まで温めて完成（強く沸騰させない）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Tonjiru with tomato added for a light, tangy flavor (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Umami-Tangy"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("pork belly", 80, "g"),
            ("daikon", 70, "g"),
            ("carrot", 0.5, "piece"),
            ("onion", 0.25, "piece"),
            ("tomato", 120, "g"),
            ("miso", 16, "g"),
            ("dashi powder", 0.4, "g"),
            ("oil", 1, "tsp"),
            ("water", 450, "ml"),
            ("green onion", 5, "g"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Chicken & Daikon Ginger Soup / 鶏大根のしょうがスープ (1 serving)
    # =========================
    def create_chicken_daikon_ginger_soup_if_not_exists():
        title = "Chicken & Daikon Ginger Soup / 鶏大根のしょうがスープ"

        instructions_text = (
            "EN:\n"
            "1) Peel daikon and slice into 7–8mm thick half-moons.\n"
            "2) Cut chicken into small bite-size pieces.\n"
            "3) Bring soup base to a boil, add chicken + daikon, simmer until cooked.\n"
            "4) Serve and top with chopped green onion if you like.\n\n"
            "JP:\n"
            "1) 大根は皮をむいて7〜8mm厚さのいちょう切りにする。\n"
            "2) 鶏肉は小さめの一口大に切る。\n"
            "3) 鍋にスープを煮立て、鶏肉・大根を加えて火が通るまで煮る。\n"
            "4) 器に盛り、好みで青ねぎを散らす。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Light Japanese chicken, daikon & ginger soup (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Light-Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("chicken thigh", 75, "g"),
            ("daikon", 100, "g"),
            ("water", 210, "ml"),
            ("tsuyu (4x)", 2, "tbsp"),
            ("ginger (grated)", 0.5, "tsp"),
            ("green onion", 1, "to taste"),  # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Vegetables
    # =========================
    # Ninjin Shirishiri / にんじんしりしり (1 serving)
    # =========================
    def create_ninjin_shirishiri_if_not_exists():
        title = "Ninjin Shirishiri / にんじんしりしり"

        instructions_text = (
            "EN:\n"
            "1) Peel carrot, slice thinly, then cut into matchsticks.\n"
            "2) Beat egg in a bowl.\n"
            "3) Heat sesame oil in a pan, stir-fry carrot until slightly soft.\n"
            "4) Season with a pinch of salt, then pour in egg and stir until set.\n"
            "5) Mix in sesame seeds and serve. Top with bonito flakes if you like.\n\n"
            "JP:\n"
            "1) にんじんは皮をむき、薄切りにしてから細切りにする。\n"
            "2) 卵は溶きほぐす。\n"
            "3) フライパンにごま油を熱し、にんじんをしんなりするまで炒める。\n"
            "4) 塩で軽く味を整え、卵を回し入れて混ぜながら火を通す。\n"
            "5) いりごまを混ぜて盛り付け、好みでかつお節をのせる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Okinawan-style carrot & egg stir-fry (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, based on original 2–3 servings -> simplified to 1 serving) ----
        items = [
            ("carrot", 80, "g"),
            ("egg", 0.5, "piece"),
            ("sesame oil", 0.5, "tbsp"),
            ("sesame seeds", 0.25, "tbsp"),
            ("salt", 1, "pinch"),
            ("katsuobushi", 1, "pinch"),  # optional (skip ok even if no master)
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Spinach, Carrot & Chicken Tender Namul / ほうれん草とにんじんとささ身のナムル (1 serving)
    # =========================
    def create_spinach_carrot_chicken_namul_if_not_exists():
        title = "Spinach, Carrot & Chicken Tender Namul / ほうれん草とにんじんとささ身のナムル"

        instructions_text = (
            "EN:\n"
            "1) Boil water. Blanch spinach briefly, then cool and squeeze water out.\n"
            "2) Julienne carrot; blanch for 30–60 seconds and drain.\n"
            "3) Poach chicken tender (sasami) until cooked through, then shred.\n"
            "4) Mix seasoning (soy sauce, sesame oil, garlic, sesame seeds, salt).\n"
            "5) Toss spinach, carrot, and chicken with seasoning. Chill and serve.\n\n"
            "JP:\n"
            "1) ほうれん草はさっと茹で、冷水に取り、水気をしぼる。\n"
            "2) にんじんは細切りにして30〜60秒ゆで、水気を切る。\n"
            "3) ささ身は茹でて火を通し、粗熱が取れたら裂く。\n"
            "4) 調味料（しょうゆ・ごま油・にんにく・ごま・塩）を混ぜる。\n"
            "5) ほうれん草・にんじん・ささ身を和えて完成。冷やしてもOK。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Korean-style namul with spinach, carrot, and chicken tender (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Sesame-Savory"
        recipe.cuisine_type = "Korean"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("spinach", 80, "g"),
            ("carrot", 50, "g"),
            ("chicken breast", 80, "g"),     # sasami ~ lean chicken
            ("soy sauce", 1, "tsp"),
            ("sesame oil", 1, "tsp"),
            ("garlic (grated)", 0.5, "tsp"),
            ("sesame seeds", 1, "tsp"),
            ("salt", 1, "pinch"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Carrot Kinpira / にんじん（人参）のきんぴら (1 serving)
    # =========================
    def create_carrot_kinpira_if_not_exists():
        title = "Carrot Kinpira / にんじん（人参）のきんぴら"

        instructions_text = (
            "EN:\n"
            "1) Julienne the carrot into thin matchsticks.\n"
            "2) Heat sesame oil in a pan and stir-fry carrot for 2–3 minutes.\n"
            "3) Add soy sauce, mirin, and sugar; stir until the liquid reduces.\n"
            "4) Finish with sesame seeds and serve.\n\n"
            "JP:\n"
            "1) にんじんを細切り（千切り）にする。\n"
            "2) フライパンにごま油を熱し、にんじんを2〜3分炒める。\n"
            "3) しょうゆ・みりん・砂糖を加え、汁気が少なくなるまで炒め絡める。\n"
            "4) 仕上げにいりごまをふって完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Japanese kinpira-style stir-fried carrots (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Sweet-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("carrot", 100, "g"),
            ("sesame oil", 1, "tsp"),
            ("soy sauce", 1, "tsp"),
            ("mirin", 1, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("sesame seeds", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Broccoli & Napa Cabbage Salt Garlic Stir-fry / ブロッコリーと白菜の塩ガーリック (1 serving)
    # =========================
    def create_broccoli_napa_cabbage_salt_garlic_if_not_exists():
        title = "Broccoli & Napa Cabbage Salt Garlic Stir-fry / ブロッコリーと白菜の塩ガーリック"

        instructions_text = (
            "EN:\n"
            "1) Cut broccoli into small florets. Chop napa cabbage into bite-size pieces.\n"
            "2) Mince garlic.\n"
            "3) Heat oil in a pan, stir-fry garlic until fragrant.\n"
            "4) Add broccoli and napa cabbage, stir-fry until tender-crisp.\n"
            "5) Season with salt and black pepper. Serve hot.\n\n"
            "JP:\n"
            "1) ブロッコリーは小房に分け、白菜は食べやすい大きさに切る。\n"
            "2) にんにくをみじん切りにする。\n"
            "3) フライパンに油を熱し、にんにくの香りを出す。\n"
            "4) ブロッコリーと白菜を加え、食感が残る程度に炒める。\n"
            "5) 塩・こしょうで味を整えて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Simple salt-garlic stir-fry with broccoli and napa cabbage (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Garlic-Salty"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("broccoli", 120, "g"),
            ("chinese cabbage", 120, "g"),   # napa cabbage
            ("garlic", 1, "clove"),
            ("oil", 1, "tsp"),
            ("salt", 1, "pinch"),
            ("black pepper", 1, "pinch"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Broccoli & Cabbage Salt Garlic Stir-fry / ブロッコリーとキャベツの塩ガーリック (1 serving)
    # =========================
    def create_broccoli_cabbage_salt_garlic_if_not_exists():
        title = "Broccoli & Cabbage Salt Garlic Stir-fry / ブロッコリーとキャベツの塩ガーリック"

        instructions_text = (
            "EN:\n"
            "1) Cut broccoli into small florets. Chop cabbage into bite-size pieces.\n"
            "2) Mince garlic.\n"
            "3) Heat oil in a pan, stir-fry garlic until fragrant.\n"
            "4) Add broccoli and cabbage, stir-fry until tender-crisp.\n"
            "5) Season with salt and black pepper. Serve hot.\n\n"
            "JP:\n"
            "1) ブロッコリーは小房に分け、キャベツは食べやすい大きさに切る。\n"
            "2) にんにくをみじん切りにする。\n"
            "3) フライパンに油を熱し、にんにくの香りを出す。\n"
            "4) ブロッコリーとキャベツを加え、食感が残る程度に炒める。\n"
            "5) 塩・こしょうで味を整えて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Simple salt-garlic stir-fry with broccoli and cabbage (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Garlic-Salty"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("broccoli", 120, "g"),
            ("cabbage", 120, "g"),
            ("garlic", 1, "clove"),
            ("oil", 1, "tsp"),
            ("salt", 1, "pinch"),
            ("black pepper", 1, "pinch"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Spinach Soy Sauce Mayo Salad / ほうれん草のしょうゆマヨサラダ (1 serving)
    # =========================
    def create_spinach_soysauce_mayo_salad_if_not_exists():
        title = "Spinach Soy Sauce Mayo Salad / ほうれん草のしょうゆマヨサラダ"

        instructions_text = (
            "EN:\n"
            "1) Blanch spinach briefly, cool in water, then squeeze well.\n"
            "2) Mix mayonnaise and soy sauce (add a little sugar if you like).\n"
            "3) Toss spinach with the dressing.\n"
            "4) Top with sesame seeds and serve.\n\n"
            "JP:\n"
            "1) ほうれん草をさっと茹でて冷水に取り、水気をしっかりしぼる。\n"
            "2) マヨネーズとしょうゆを混ぜる（好みで砂糖少々）。\n"
            "3) ほうれん草を和える。\n"
            "4) いりごまをふって完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Simple spinach salad with soy sauce & mayonnaise (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 8
        recipe.taste_profile = "Creamy-Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("spinach", 90, "g"),
            ("mayonnaise", 15, "g"),
            ("soy sauce", 6, "g"),
            ("sesame seeds", 3, "g"),
            ("sugar", 1, "g"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Spinach & Bacon Butter Stir-fry / バターの香りが食欲をそそる！ほうれん草ベーコン炒め (1 serving)
    # =========================
    def create_spinach_bacon_butter_stirfry_if_not_exists():
        title = "Spinach & Bacon Butter Stir-fry / バターの香りが食欲をそそる！ほうれん草ベーコン炒め"

        instructions_text = (
            "EN:\n"
            "1) Wash spinach and cut into 4–5 cm lengths. Slice bacon.\n"
            "2) Heat a pan, melt butter, and stir-fry bacon.\n"
            "3) Add spinach and stir-fry quickly until just wilted.\n"
            "4) Season with salt and black pepper. Serve.\n\n"
            "JP:\n"
            "1) ほうれん草は洗って4〜5cmに切り、ベーコンは食べやすく切る。\n"
            "2) フライパンでバターを溶かし、ベーコンを炒める。\n"
            "3) ほうれん草を加えてさっと炒め、しんなりしたらOK。\n"
            "4) 塩・黒こしょうで味を整えて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Simple spinach & bacon stir-fry with buttery aroma (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 8
        recipe.taste_profile = "Buttery-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("spinach", 90, "g"),
            ("bacon", 40, "g"),
            ("butter", 8, "g"),          # ~1/2 tbsp
            ("salt", 1, "pinch"),
            ("black pepper", 1, "pinch"),
        ]
        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Microwave Mushroom Soy Pickle / レンジで！きのこのしぼ生漬け【味つけは生しょうゆだけ】 (1 serving)
    # =========================
    def create_microwave_mushroom_shibotsuke_if_not_exists():
        title = "Microwave Mushroom Soy Pickle / レンジで！きのこのしぼ生漬け【味つけは生しょうゆだけ】"

        instructions_text = (
            "EN:\n"
            "1) Wipe mushrooms clean and tear/slice into bite-size pieces.\n"
            "2) Put mushrooms in a microwave-safe bowl, cover loosely.\n"
            "3) Microwave until mushrooms release moisture (about 2–3 minutes).\n"
            "4) Drain and squeeze lightly to remove excess liquid.\n"
            "5) Season only with fresh soy sauce, mix well.\n"
            "6) Chill for a few minutes and serve.\n\n"
            "JP:\n"
            "1) きのこは汚れをふき取り、食べやすく裂く/切る。\n"
            "2) 耐熱ボウルに入れ、ふんわりラップをする。\n"
            "3) レンジで加熱し、水分が出たらOK（目安2〜3分）。\n"
            "4) ざるにあげ、軽くしぼって水気を切る。\n"
            "5) 生しょうゆだけで味付けし、よく和える。\n"
            "6) 少し冷やして完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Microwave mushroom shibotsuke seasoned only with fresh soy sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 6
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("mushrooms", 120, "g"),      # mixed mushrooms
            ("soy sauce", 2, "tsp"),      # 生しょうゆ
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Japanese Lettuce Salad with Plenty of Mushrooms / きのこたっぷり和風レタスサラダ【しめじを電子レンジで手軽に調理】 (1 serving)
    # =========================
    def create_mushroom_japanese_lettuce_salad_if_not_exists():
        title = "Japanese Lettuce Salad with Plenty of Mushrooms / きのこたっぷり和風レタスサラダ【しめじを電子レンジで手軽に調理】"

        instructions_text = (
            "EN:\n"
            "1) Separate shimeji mushrooms and put into a microwave-safe bowl.\n"
            "2) Cover loosely and microwave 2–3 minutes. Let cool; drain liquid.\n"
            "3) Tear lettuce into bite-size pieces.\n"
            "4) Mix dressing (soy sauce + vinegar + sesame oil + sugar).\n"
            "5) Toss lettuce and mushrooms with dressing. Top with sesame seeds.\n\n"
            "JP:\n"
            "1) しめじは小房に分け、耐熱ボウルに入れる。\n"
            "2) ふんわりラップをしてレンジで2〜3分加熱。冷まして汁気を切る。\n"
            "3) レタスは食べやすくちぎる。\n"
            "4) ドレッシング（しょうゆ＋酢＋ごま油＋砂糖）を混ぜる。\n"
            "5) レタスとしめじを和え、いりごまをかけて完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Light Japanese-style lettuce salad with lots of shimeji mushrooms (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Umami-Tangy"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("lettuce", 80, "g"),
            ("mushrooms", 120, "g"),      # shimeji
            ("soy sauce", 1, "tsp"),
            ("vinegar", 1, "tsp"),
            ("sesame oil", 0.5, "tsp"),
            ("sugar", 0.5, "tsp"),
            ("sesame seeds", 1, "tsp"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Daikon & Bean Sprouts Butter Soy Stir-fry / 大根ともやしのバター醤油 (1 serving)
    # =========================
    def create_daikon_beansprouts_butter_soy_if_not_exists():
        title = "Daikon & Bean Sprouts Butter Soy Stir-fry / 大根ともやしのバター醤油"

        instructions_text = (
            "EN:\n"
            "1) Cut daikon into thin strips (julienne). Rinse bean sprouts and drain.\n"
            "2) Heat a pan, melt butter.\n"
            "3) Add daikon and stir-fry 2–3 minutes.\n"
            "4) Add bean sprouts and stir-fry quickly.\n"
            "5) Add soy sauce, toss well, and finish with black pepper if you like.\n\n"
            "JP:\n"
            "1) 大根は細切りにし、もやしは洗って水気を切る。\n"
            "2) フライパンでバターを溶かす。\n"
            "3) 大根を入れて2〜3分炒める。\n"
            "4) もやしを加えてさっと炒める。\n"
            "5) しょうゆを回し入れて炒め合わせ、好みで黒こしょう。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Simple daikon and bean sprout stir-fry with butter & soy sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Buttery-Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("daikon", 120, "g"),
            ("bean sprouts", 120, "g"),
            ("butter", 8, "g"),
            ("soy sauce", 1, "tsp"),
            ("black pepper", 1, "pinch"),  # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Sukiyaki-style Koya Tofu Meat-Tofu / すき焼き風 高野豆腐の肉豆腐 (1 serving)
    # =========================
    def create_sukiyaki_koya_tofu_meat_tofu_if_not_exists():
        title = "Sukiyaki-style Koya Tofu Meat-Tofu / すき焼き風 高野豆腐の肉豆腐"

        instructions_text = (
            "EN:\n"
            "1) Rehydrate koya tofu in warm water, then squeeze gently and cut into bite-size pieces.\n"
            "2) Slice onion and mushrooms.\n"
            "3) Heat a pan, stir-fry beef until color changes.\n"
            "4) Add onion and mushrooms, stir-fry briefly.\n"
            "5) Add broth + soy sauce + mirin + sugar, then add koya tofu.\n"
            "6) Simmer 8–10 minutes until flavors soak in.\n"
            "7) Serve (optional: top with green onion or an egg).\n\n"
            "JP:\n"
            "1) 高野豆腐をぬるま湯で戻し、軽くしぼって食べやすく切る。\n"
            "2) 玉ねぎ・きのこを切る。\n"
            "3) フライパンで牛肉を色が変わるまで炒める。\n"
            "4) 玉ねぎ・きのこを加えてさっと炒める。\n"
            "5) だし＋しょうゆ＋みりん＋砂糖を入れ、高野豆腐を加える。\n"
            "6) 8〜10分ほど煮て味を含ませる。\n"
            "7) 器に盛り、好みで青ねぎや卵をのせる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Sukiyaki-style meat-tofu using koya tofu (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 25
        recipe.taste_profile = "Sweet-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("koya tofu", 1, "piece"),
            ("beef", 120, "g"),
            ("onion", 0.5, "piece"),
            ("mushrooms", 80, "g"),
            ("soy sauce", 1.5, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("sugar", 1, "tsp"),
            ("water", 250, "ml"),
            ("green onion", 5, "g"),   # optional
            ("egg", 1, "piece"),       # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Garlic Soy Tofu Steak / 豆腐ステーキ にんにくじょうゆ (1 serving)
    # =========================
    def create_tofu_steak_garlic_soy_if_not_exists():
        title = "Garlic Soy Tofu Steak / 豆腐ステーキ にんにくじょうゆ"

        instructions_text = (
            "EN:\n"
            "1) Drain tofu well (wrap in paper towel and press 10 minutes).\n"
            "2) Slice tofu into thick pieces and lightly coat with starch if desired.\n"
            "3) Heat oil in a pan and pan-fry tofu until golden on both sides.\n"
            "4) Add minced garlic and sauté briefly.\n"
            "5) Add soy sauce + mirin + a little sugar, coat tofu.\n"
            "6) Serve hot (optional: top with green onion).\n\n"
            "JP:\n"
            "1) 豆腐はしっかり水切りする（ペーパーで包んで10分ほど）。\n"
            "2) 厚めに切り、好みで片栗粉を薄くまぶす。\n"
            "3) フライパンに油を熱し、両面こんがり焼く。\n"
            "4) にんにくを加えて香りを出す。\n"
            "5) しょうゆ＋みりん＋砂糖少々を入れ、豆腐に絡める。\n"
            "6) 器に盛り、好みでねぎをのせる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Pan-fried tofu steak seasoned with garlic soy sauce (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Garlic-Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("firm tofu", 200, "g"),
            ("oil", 1, "tsp"),
            ("garlic", 6, "g"),          # ~2 cloves
            ("soy sauce", 1, "tbsp"),
            ("mirin", 1, "tbsp"),
            ("sugar", 0.5, "tsp"),
            ("katakuriko", 1, "tsp"),    # optional coating
            ("green onion", 5, "g"),     # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Addictive Salt Sauce Infinite Cabbage / やみつき！塩だれ無限キャベツ (1 serving)
    # =========================
    def create_shiodare_mugen_cabbage_if_not_exists():
        title = "Addictive Salt Sauce Infinite Cabbage / やみつき！塩だれ無限キャベツ"

        instructions_text = (
            "EN:\n"
            "1) Shred cabbage into bite-size pieces.\n"
            "2) Mix salt sauce: sesame oil + salt + garlic + chicken stock powder (optional).\n"
            "3) Toss cabbage with the sauce well.\n"
            "4) Top with sesame seeds and nori if you like. Chill 5 minutes and serve.\n\n"
            "JP:\n"
            "1) キャベツを食べやすくちぎる（または千切り）。\n"
            "2) 塩だれ（ごま油＋塩＋にんにく＋鶏がらスープの素※好み）を混ぜる。\n"
            "3) キャベツとよく和える。\n"
            "4) いりごま・刻み海苔をのせてもOK。5分ほど冷やして完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Simple addictive cabbage salad with salty sesame dressing (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 5
        recipe.taste_profile = "Salty-Sesame"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("cabbage", 150, "g"),
            ("sesame oil", 1, "tsp"),
            ("salt", 1, "pinch"),
            ("garlic", 3, "g"),              # ~1 clove
            ("chicken stock", 1, "g"),       # optional (鶏がらスープの素)
            ("sesame seeds", 1, "tsp"),      # optional
            ("nori", 1, "g"),                # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Skin-on Potato Salt Kinpira / 皮つきジャガイモの塩きんぴら (1 serving)
    # =========================
    def create_skin_on_potato_salt_kinpira_if_not_exists():
        title = "Skin-on Potato Salt Kinpira / 皮つきジャガイモの塩きんぴら"

        instructions_text = (
            "EN:\n"
            "1) Wash potato well (keep skin), cut into thin matchsticks.\n"
            "2) Soak briefly in water, then drain.\n"
            "3) Heat oil in a pan, stir-fry potato until slightly translucent.\n"
            "4) Season with salt and black pepper.\n"
            "5) Finish with sesame seeds (optional). Serve.\n\n"
            "JP:\n"
            "1) じゃがいもはよく洗い、皮つきのまま細切りにする。\n"
            "2) さっと水にさらして水気を切る。\n"
            "3) フライパンに油を熱し、じゃがいもを炒める。\n"
            "4) 塩・こしょうで味付けする。\n"
            "5) 好みでいりごまをふって完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        #  NULL防止
        recipe.description = "Simple salt-seasoned kinpira using skin-on potatoes (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 12
        recipe.taste_profile = "Salty"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("potato", 180, "g"),
            ("oil", 1, "tsp"),
            ("salt", 1, "pinch"),
            ("black pepper", 1, "pinch"),
            ("sesame seeds", 1, "tsp"),   # optional
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Shredded Potato Aonori Cheese Bake / せん切りじゃがいもの青のりチーズ焼き (1 serving)
    # =========================
    def create_shredded_potato_aonori_cheese_yaki_if_not_exists():
        title = "Shredded Potato Aonori Cheese Bake / せん切りじゃがいもの青のりチーズ焼き"

        instructions_text = (
            "EN:\n"
            "1) Julienne potato into thin strips. Rinse quickly and drain well.\n"
            "2) Mix potato with cheese, aonori, and a pinch of salt.\n"
            "3) Heat a pan with a little oil.\n"
            "4) Spread mixture flat, press lightly, and cook until golden.\n"
            "5) Flip and cook the other side until crispy and cheese melts.\n"
            "6) Cut and serve.\n\n"
            "JP:\n"
            "1) じゃがいもをせん切りにし、さっと洗って水気を切る。\n"
            "2) じゃがいもにチーズ・青のり・塩ひとつまみを混ぜる。\n"
            "3) フライパンに少量の油を熱する。\n"
            "4) 平らに広げて押さえ、こんがり焼く。\n"
            "5) 裏返してもう片面もカリッと焼き、チーズが溶けたらOK。\n"
            "6) 食べやすく切って完成。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Crispy shredded potato pancake with aonori and cheese (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Cheesy-Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, estimate) ----
        items = [
            ("potato", 200, "g"),
            ("cheese", 30, "g"),
            ("aonori", 1, "g"),
            ("salt", 1, "pinch"),
            ("oil", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    #Egg
    # =========================
    # Tamagoyaki (Japanese Rolled Omelet) / たまご焼き (1 serving)
    # =========================
    def create_tamagoyaki_if_not_exists():
        title = "Tamagoyaki / たまご焼き"

        instructions_text = (
            "EN:\n"
            "1) Crack egg into a bowl and beat (cutting the whites) until smooth.\n"
            "2) Add okazu-tsuyu (seasoned sauce) and mix.\n"
            "3) Heat an omelet pan on medium heat, lightly oil it.\n"
            "4) Pour about 1/3 of the egg mixture and spread thinly.\n"
            "5) When it starts to set, roll from the far side toward you and move it back.\n"
            "6) Oil the empty area, pour half of the remaining egg, lift the roll so egg flows under it, then roll again.\n"
            "7) Repeat once more with the rest, cook through.\n"
            "8) Rest briefly, then cut into bite-size pieces.\n\n"
            "JP:\n"
            "1) ボウルに卵を割り入れ、白身を切るように溶きほぐす。\n"
            "2) おかずつゆを加えてさらに混ぜ合わせる。\n"
            "3) 卵焼き器に油を入れて中火で熱する。\n"
            "4) 卵液の1/3量を入れて全体に広げる。\n"
            "5) 固まってきたら奥から手前に巻いて奥に移動させる。\n"
            "6) 空いた部分に油をなじませ、残りの半量を入れ、卵焼きを少し持ち上げて下にも流し入れて巻く。\n"
            "7) 同じ作業をもう一度繰り返して焼き上げる。\n"
            "8) 粗熱を取って食べやすい大きさに切る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Simple Japanese rolled omelet (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Savory"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, converted from 2 servings) ----
        items = [
            ("egg", 50, "g"),
            ("okazu tsuyu", 1, "tsp"),   # キッコーマン基本のおかずつゆ
            ("oil", 1, "tsp"),           # サラダ油（適量 → 目安）
        ]

        for name, qty, unit in items:
            db.session.add(Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit))

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Japanese-Style Pickled Boiled Eggs & Quail Eggs / ゆで卵とうずら卵の和風ピクルス (1 serving)
    # =========================
    def create_wafu_pickled_boiled_eggs_if_not_exists():
        title = "Japanese-Style Pickled Boiled Eggs & Quail Eggs / ゆで卵とうずら卵の和風ピクルス"

        instructions_text = (
            "EN:\n"
            "1) Mix the pickling liquid (soy sauce + vinegar + sugar + dried chili) in a thick plastic bag.\n"
            "2) Add boiled egg and drained quail eggs.\n"
            "3) Remove air, seal, and marinate in the fridge for at least 3 hours.\n"
            "4) Turn the bag occasionally so everything pickles evenly.\n\n"
            "JP:\n"
            "1) 厚手のポリ袋に(A)（しょうゆ＋酢＋砂糖＋赤唐辛子）を入れて混ぜる。\n"
            "2) ゆで卵とうずら卵（水煮）を入れる。\n"
            "3) 空気を抜いて口を閉じ、冷蔵庫で3時間以上漬ける。\n"
            "4) ときどき上下を返して味をなじませる。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Japanese-style pickled eggs in soy-vinegar marinade (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 5  # + marinate time
        recipe.taste_profile = "Sweet-Sour"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False  # chili included (optional)

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, scaled from 4 servings) ----
        items = [
            ("egg", 50, "g"),
            ("eggs", 18, "g"),

            # (A) pickling liquid
            ("dried red chili", 0.2, "g"),   # optional
            ("soy sauce", 7.5, "ml"),
            ("vinegar", 7.5, "ml"),
            ("sugar", 2, "g"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Basic Shirodashi Dashimaki Tamago / 白だしで作る基本のだし巻きたまご (1 serving)
    # =========================
    def create_basic_shirodashi_dashimaki_tamago_if_not_exists():
        title = "Basic Shirodashi Dashimaki Tamago / 白だしで作る基本のだし巻きたまご"

        instructions_text = (
            "EN:\n"
            "1) Beat eggs well, cutting whites with chopsticks.\n"
            "2) Mix in shirodashi + water (dashi mixture).\n"
            "3) Heat an omelet pan, wipe with oil lightly.\n"
            "4) Pour 1/3–1/4 of egg mixture thinly.\n"
            "5) When set, roll from back to front.\n"
            "6) Move roll back, oil the empty area, add same amount of egg mixture.\n"
            "7) Repeat rolling 2–3 times until done.\n"
            "8) Rest 2–3 minutes, slice, serve (optional: shiso + grated daikon).\n\n"
            "JP:\n"
            "1) 卵を溶きほぐし、箸で切るようにしてよく混ぜる。\n"
            "2) 白だし＋水（だし）を加えて混ぜる。\n"
            "3) 卵焼き器に油を入れ、キッチンペーパーで薄くなじませる。\n"
            "4) 卵液を1/3〜1/4量流して薄く広げる。\n"
            "5) 固まってきたら奥から手前に巻く。\n"
            "6) 巻いた卵を奥へ移動→空いた所に油→同量の卵液→下にも流し入れて巻く。\n"
            "7) これを2〜3回繰り返して焼き上げる。\n"
            "8) 火を止めて2〜3分休ませ、切って盛る（好みで青じそ・大根おろし）。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Classic Japanese dashimaki tamago using shirodashi (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 10
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, approximated from 2-servings recipe) ----
        # Original (2 servings): egg 3, shirodashi 1 tbsp, water 2 tbsp, oil
        # 1 serving: egg ~ 2, water ~ 15 ml, dashi ~ small
        items = [
            ("egg", 100, "g"),
            ("water", 15, "ml"),
            ("dashi powder", 0.4, "g"),   # approximate for shirodashi flavor
            ("oil", 1, "tsp"),
            ("shiso", 1, "g"),         # optional
            ("daikon", 30, "g"),          # optional (grated)
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Bean Sprout & Egg Sansho Stir-fry / もやしと卵の山椒炒め (1 serving)
    # =========================
    def create_moyashi_egg_sansho_stirfry_if_not_exists():
        title = "Bean Sprout & Egg Sansho Stir-fry / もやしと卵の山椒炒め"

        instructions_text = (
            "EN:\n"
            "1) Trim bean sprout roots if needed. Beat the egg.\n"
            "2) Heat salad oil in a pan over medium heat. Stir-fry bean sprouts until slightly soft.\n"
            "3) Add seasoning (soy sauce) and toss quickly.\n"
            "4) Pour in beaten egg and stir largely. When egg is almost set, season with salt and sansho.\n"
            "5) Serve.\n\n"
            "JP:\n"
            "1) もやしはひげ根を取る。卵は割りほぐす。\n"
            "2) フライパンに油を中火で熱し、もやしを炒める。\n"
            "3) 調味料（しょうゆ）を加えてからめる。\n"
            "4) 溶き卵を加えて大きく混ぜながら炒め、卵にほぼ火が通ったら塩・粉山椒で仕上げる。\n"
            "5) 器に盛る。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止
        recipe.description = "Quick bean sprout & egg stir-fry finished with sansho (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Peppery-Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = False

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving) ----
        items = [
            ("bean sprouts", 100, "g"),
            ("egg", 50, "g"),
            ("salt", 0.25, "tsp"),
            ("sansho powder", 0.125, "tsp"),
            ("oil", 1, "tsp"),

            # (A) seasoning (doc shows "(A)" but list not visible in extracted text)
            ("soy sauce", 1, "tsp"),
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # =========================
    # Spinach & Burdock Egg-Toji (Veggie Rich) / ほうれん草とごぼうの卵とじ【野菜たっぷりおかず】 (1 serving)
    # =========================
    def create_spinach_burdock_egg_toji_if_not_exists():
        title = "Spinach & Burdock Egg-Toji / ほうれん草とごぼうの卵とじ【野菜たっぷりおかず】"

        instructions_text = (
            "EN:\n"
            "1) Pour hot water over aburaage (fried tofu) to remove oil, squeeze, and slice.\n"
            "2) Boil spinach about 1 minute, cool in cold water, squeeze well, cut into 3cm pieces.\n"
            "3) Slice green onion diagonally. Shave burdock (sasagaki), soak briefly, drain well.\n"
            "4) Beat egg, mix egg-seasoning (soy sauce + mirin).\n"
            "5) Heat sesame oil, stir-fry burdock until oil coats.\n"
            "6) Add green onion, stir-fry until softened.\n"
            "7) Add mixed broth seasoning + water, then add aburaage and spinach; bring to a boil.\n"
            "8) Pour egg mixture in a circle, cover, cook on low-medium until desired firmness.\n\n"
            "JP:\n"
            "1) 油揚げに熱湯をかけて油抜きし、水気をしぼって1cm幅に切る。\n"
            "2) ほうれん草は約1分ゆでて冷水に取り、水気をしぼって3cm長さに切る。\n"
            "3) ねぎは斜め薄切り。ごぼうはささがきにして水にさらし、水気を切る。\n"
            "4) 卵を溶き、卵液用（しょうゆ＋みりん）を混ぜる。\n"
            "5) フライパンにごま油を中火で熱し、ごぼうを炒めて油を回す。\n"
            "6) ねぎを加えてしんなりするまで炒める。\n"
            "7) 合わせ調味料＋水を入れ、油揚げ・ほうれん草を加えてひと煮立ち。\n"
            "8) 卵液を回し入れ、ふたをして弱めの中火で好みの固さまで火を通す。"
        )

        recipe = Recipe.query.filter_by(title=title, user_id=user.id).first()

        if recipe:
            print(f"Recipe '{title}' exists -> updating")
        else:
            recipe = Recipe(user_id=user.id, title=title)
            db.session.add(recipe)

        # NULL防止 & base fields
        recipe.description = "Spinach + burdock egg-toji with aburaage (1 serving / 一人前)"
        recipe.instructions = instructions_text
        recipe.servings = 1
        recipe.cook_time_minutes = 15
        recipe.taste_profile = "Umami"
        recipe.cuisine_type = "Japanese"
        recipe.is_child_friendly = True

        db.session.flush()

        # reset ingredients
        Ingredient.query.filter_by(recipe_id=recipe.id).delete()
        db.session.flush()

        # ---- Ingredients (1 serving, converted from 2 servings -> 1/2) ----
        # NOTE: "piece" မသုံးဘဲ g/ml/tsp/tbsp ပဲသုံးထားတယ်
        items = [
            # main
            ("aburaage", 30, "g"),       # 1 sheet ≈ 30g (approx)
            ("spinach", 60, "g"),
            ("green onion", 50, "g"),
            ("burdock", 65, "g"),
            ("egg", 50, "g"),           # 1 egg ≈ 50g (edible portion approx)

            # oil
            ("sesame oil", 0.25, "tbsp"),  # 1/2 tbsp -> 1/4 tbsp

            # (A) egg-seasoning
            ("soy sauce", 0.125, "tsp"),   # 1/4 tsp -> 1/8 tsp
            ("mirin", 0.5, "tsp"),         # 1 tsp -> 1/2 tsp

            # (B) broth seasoning
            ("shirodashi", 0.5, "tbsp"),   # 1 tbsp -> 1/2 tbsp
            ("mirin", 0.5, "tbsp"),        # 1 tbsp -> 1/2 tbsp
            ("cooking sake", 0.5, "tbsp"), # 1 tbsp -> 1/2 tbsp
            ("soy sauce", 0.25, "tbsp"),   # 1/2 tbsp -> 1/4 tbsp
            ("water", 40, "ml"),           # 80ml -> 40ml
        ]

        for name, qty, unit in items:
            db.session.add(
                Ingredient(recipe_id=recipe.id, name=name, quantity=qty, unit=unit)
            )

        if recipe.total_calories is None:
            recipe.total_calories = 0

        db.session.commit()
        print(f"Created/Updated: {title}")

    # ---------------------------
    # 3) Run seed
    # ---------------------------
    #Chicken(Japanese Style)
    create_karaage_if_not_exists()
    create_teriyaki_if_not_exists()
    create_japanese_curry_if_not_exists()
    create_teriyaki_chicken_pizza_if_not_exists()
    create_yakitori_if_not_exists()
    create_oyakodon_if_not_exists()
    create_turnip_chicken_miso_soup_if_not_exists()
    create_healthy_teriyaki_chicken_if_not_exists()
    create_healthy_teriyaki_chicken_if_not_exists()
    create_healthy_chicken_tender_yakitori_if_not_exists()
    create_lg_tortilla_sushi_if_not_exists()
    create_teriyaki_mayo_chicken_rice_bowl_if_not_exists()
    create_japanese_detox_vegetable_soup_if_not_exists()
    create_non_fried_healthy_chicken_karaage_if_not_exists()
    create_chicken_soboro_don_if_not_exists()
    create_chicken_ball_nabe_if_not_exists()

    #Chicken(Chinese Style)
    create_chinese_bbq_chicken_if_not_exists()
    create_chinese_cabbage_stirfry_if_not_exists()
    create_chinese_lemon_chicken_if_not_exists()
    create_chinese_noodle_soup_if_not_exists()
    create_chinese_stir_fry_chicken_hearts_if_not_exists()
    create_chinese_chicken_eggplant_if_not_exists()
    create_chicken_soup_bitter_melon_pineapple_if_not_exists()
    create_sweet_spicy_chinese_chicken_if_not_exists()

    #Chicken(Korean Style)
    create_korean_chicken_bulgogi_kimbap_if_not_exists()
    create_korean_roast_chicken_thighs_if_not_exists()
    create_korean_fried_chicken_if_not_exists()
    create_spicy_korean_chicken_hot_pot_if_not_exists()
    create_dak_galbi_if_not_exists()
    create_korean_sweet_sour_chicken_if_not_exists()
    create_korean_spicy_chicken_stew_if_not_exists()
    create_korean_chicken_legs_if_not_exists()
    create_korean_bibimbap_with_chicken_if_not_exists()
    create_korean_chicken_wings_bonchon_if_not_exists()
    create_boiled_chicken_korean_dressing_if_not_exists()
    create_chicken_ginseng_soup_if_not_exists()
    create_korean_dak_gomtang_gukbap_if_not_exists()

    #Chicken(Burmese Style)
    create_burmese_coconut_turmeric_chicken_if_not_exists()
    create_burmese_chicken_curry_seepyan_if_not_exists()
    create_burmese_fragrant_chicken_potato_curry_if_not_exists()
    create_burmese_fragrant_chicken_bottle_gourd_curry_if_not_exists()
    create_burmese_chicken_yellow_split_pea_curry_if_not_exists()
    create_burmese_chicken_tendon_gizzard_curry_if_not_exists()
    create_burmese_spicy_roasted_chicken_cabbage_salad_if_not_exists()
    create_burmese_spiced_chicken_curry_if_not_exists()

    #Chicken(Thai Style)
    create_t1_sweet_spicy_thai_chicken_if_not_exists()
    create_t2_thai_basil_chicken_if_not_exists()
    create_t3_thai_green_chicken_curry_if_not_exists()
    create_t4_chili_garlic_chicken_if_not_exists()
    create_t5_phat_kaphrao_if_not_exists()
    create_kung_pao_chicken_if_not_exists()
    create_t7_thai_green_chicken_curry_if_not_exists()
    create_t8_thai_fried_chicken_if_not_exists()
    create_t9_chili_garlic_chicken_if_not_exists()
    create_t10_phat_kaphrao_if_not_exists()

    #Chicken(Western Style)
    create_w1_slow_cooker_chicken_breast_if_not_exists()
    create_w2_baked_chicken_wings_if_not_exists()
    create_w3_poulet_chasseur_if_not_exists()
    create_w4_poulet_basquaise_if_not_exists()
    create_arroz_con_pollo_if_not_exists()
    create_pollo_alla_cacciatora_if_not_exists()
    create_w7_creamy_spinach_chicken_if_not_exists()
    create_w8_homemade_chicken_nuggets_if_not_exists()
    create_w9_pesto_pasta_with_chicken_if_not_exists()
    create_w10_chicken_caesar_wrap_if_not_exists()

    #Chicken(India Style)
    create_chicken_korma_if_not_exists()
    create_i2_chicken_tikka_masala_if_not_exists()
    create_slow_cooker_coconut_curry_chicken_if_not_exists()
    create_i4_butter_chicken_if_not_exists()
    create_i5_chicken_biryani_if_not_exists()
    create_i6_chicken_vindaloo_if_not_exists()
    create_i7_chicken_saag_if_not_exists()
    create_i8_chicken_shawarma_bowl_if_not_exists()
    create_i9_mango_chicken_curry_if_not_exists()
    create_i10_sheet_pan_chicken_curry_dinner_if_not_exists()

    #======Beef========
    #Beef(Japanese Style)
    create_colorful_chinjao_rosu_if_not_exists()
    create_beef_daikon_stirfry_if_not_exists()
    create_beef_gobo_shigureni_if_not_exists()
    create_beef_cabbage_blackpepper_if_not_exists()
    create_eggplant_beef_stirfry_if_not_exists()
    create_beef_tomato_soysauce_if_not_exists()
    create_shungiku_beef_butter_if_not_exists()
    create_beef_mushroom_bulgogi_style_if_not_exists()
    create_kokuuma_gyudon_if_not_exists()
    create_nikudofu_if_not_exists()

    #Beef(Chinese Style)
    create_beef_broccoli_chinese_stirfry_if_not_exists()
    create_beef_pepper_carrot_onion_chinese_stirfry_if_not_exists()
    create_chinese_miso_akameimo_stirfry_if_not_exists()
    create_indo_chinese_beef_sizzling_if_not_exists()
    create_chinese_beef_shabu_lettuce_wakame_salad_if_not_exists()
    create_chinese_bifuteki_if_not_exists()

    #Beef(Korean Style)
    create_korean_beef_bulgogi_stirfry_if_not_exists()
    create_korean_nikujaga_if_not_exists()
    create_korean_bulgogi_stirfry_if_not_exists()
    create_korean_spicy_beef_tofu_summerveggie_stirfry_if_not_exists()
    create_korean_spicy_kaga_cucumber_beef_stew_if_not_exists()
    create_mild_korean_japchae_if_not_exists()
    create_korean_beef_zenmai_stirfry_with_sprouts_if_not_exists()
    create_korean_beef_chijimi_if_not_exists()
    create_korean_soy_braised_beef_if_not_exists()
    create_korean_beef_mandu_if_not_exists()

    #Beef(Thai Style)
    create_thai_beef_tomato_nira_egg_stirfry_if_not_exists()
    create_thai_beef_padang_curry_if_not_exists()
    create_thai_spicy_beef_salad_if_not_exists()
    create_thai_beef_komatsuna_oyster_if_not_exists()
    create_thai_beef_eggplant_stirfry_if_not_exists()
    create_thai_shiso_beef_rolls_if_not_exists()
    create_thai_dry_curry_if_not_exists()
    create_ethnic_beef_steak_glassnoodle_salad_if_not_exists()
    create_yam_nua_thai_beef_salad_if_not_exists()
    create_thai_beef_basil_stirfry_rice_if_not_exists()

    #Beef(Burmese Style)
    create_ame_hnat_burmese_braised_beef_curry_if_not_exists()
    create_burmese_beef_curry_with_potatoes_if_not_exists()
    create_burmese_beef_noodles_mont_di_if_not_exists()
    create_aromatic_burmese_coconut_beef_curry_if_not_exists()
    create_burmese_beef_fry_if_not_exists()

    #Saba
    create_refreshing_fried_salted_mackerel_if_not_exists()
    create_saba_nanbanzuke_if_not_exists()
    create_saba_tatsutaage_if_not_exists()
    create_saba_misoni_if_not_exists()
    create_saba_sauce_simmer_if_not_exists()
    create_shime_saba_if_not_exists()
    create_saba_sappari_age_if_not_exists()
    create_saba_potato_lemon_stirfry_if_not_exists()
    create_saba_shoyu_ni_if_not_exists()
    create_saba_curry_saute_if_not_exists()

    #Shake
    create_salmon_cabbage_umadashi_steam_if_not_exists()
    create_sake_jaga_butter_soy_if_not_exists()
    create_salmon_fried_rice_if_not_exists()
    create_sake_fried_rice_if_not_exists()
    create_salmon_yakizuke_if_not_exists()
    create_salmon_root_veg_simmer_if_not_exists()
    create_salmon_spring_veg_lemon_stirfry_if_not_exists()
    create_salmon_potato_broccoli_shiboritate_if_not_exists()
    create_salmon_mushrooms_butter_soy_if_not_exists()
    create_salmon_cabbage_umadashi_steam_if_not_exists()

    #Hoke
    create_hokke_tsumire_soup_if_not_exists()
    create_hokke_kabayaki_if_not_exists()
    create_hokke_himono_karaage_if_not_exists()
    create_hokke_tatsutaage_if_not_exists()
    create_hokke_misoni_if_not_exists()
    create_hokke_sauce_yaki_if_not_exists()
    create_hokke_chanchanyaki_if_not_exists()
    create_hokke_hakusai_kombu_mushi_if_not_exists()
    create_hokke_shioyaki_if_not_exists()
    create_hokke_butter_soysauce_yaki_if_not_exists()

    #Pork(Japanese Style)
    create_butabara_daikon_teriyaki_if_not_exists()
    create_pork_belly_eggplant_onion_shogayaki_if_not_exists()
    create_pork_nira_onion_stamina_amakara_if_not_exists()
    create_komatsuna_pork_stirfry_if_not_exists()
    create_chen_mapo_tofu_if_not_exists()
    create_porkbelly_daikon_umakara_japchae_if_not_exists()
    create_kale_pork_chanpuru_if_not_exists()

    #Pork(Korea Style)
    create_pork_eggplant_ginger_yaki_if_not_exists()
    create_shiokoji_pork_korean_lettuce_wrap_if_not_exists()
    create_korean_kimchi_fried_rice_egg_groundmeat_komatsuna_if_not_exists()
    create_korean_bossam_if_not_exists()
    create_korean_pork_kimchi_stirfry_tofu_if_not_exists()
    create_takenoko_pork_korean_stir_braise_if_not_exists()
    create_korean_miso_pork_stirfry_if_not_exists()
    create_korean_pork_belly_don_if_not_exists()

    #Soup
    create_onion_wakame_miso_soup_if_not_exists()
    create_aburi_sake_daikon_miso_soup_if_not_exists()
    create_cabbage_egg_miso_soup_if_not_exists()
    create_nameko_miso_soup_if_not_exists()
    create_tofu_aburaage_miso_soup_if_not_exists()
    create_eggplant_onion_miso_soup_if_not_exists()
    create_moyashi_egg_miso_soup_if_not_exists()
    create_chicken_thigh_veggie_hearty_soup_if_not_exists()
    create_tonjiru_if_not_exists()
    create_tomato_tonjiru_if_not_exists()
    create_chicken_daikon_ginger_soup_if_not_exists()
    
    #Vegetables
    create_ninjin_shirishiri_if_not_exists()
    create_spinach_carrot_chicken_namul_if_not_exists()
    create_carrot_kinpira_if_not_exists()
    create_broccoli_napa_cabbage_salt_garlic_if_not_exists()
    create_broccoli_cabbage_salt_garlic_if_not_exists()
    create_spinach_soysauce_mayo_salad_if_not_exists()
    create_spinach_bacon_butter_stirfry_if_not_exists()
    create_microwave_mushroom_shibotsuke_if_not_exists()
    create_mushroom_japanese_lettuce_salad_if_not_exists()
    create_daikon_beansprouts_butter_soy_if_not_exists()
    create_sukiyaki_koya_tofu_meat_tofu_if_not_exists()
    create_tofu_steak_garlic_soy_if_not_exists()
    create_shiodare_mugen_cabbage_if_not_exists()
    create_skin_on_potato_salt_kinpira_if_not_exists()
    create_shredded_potato_aonori_cheese_yaki_if_not_exists()

    #Egg
    create_tamagoyaki_if_not_exists()
    create_wafu_pickled_boiled_eggs_if_not_exists()
    create_basic_shirodashi_dashimaki_tamago_if_not_exists()
    create_moyashi_egg_sansho_stirfry_if_not_exists()
    create_spinach_burdock_egg_toji_if_not_exists()
    
    print("Seeding done!!!")