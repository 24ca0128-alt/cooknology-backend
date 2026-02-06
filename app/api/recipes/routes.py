from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models import User, Recipe, Ingredient
from sqlalchemy import or_
from app.services.nutrition import calculate_recipe_calories

recipes_bp = Blueprint("recipes", __name__)

# --- HELPER FUNCTIONS ---
SYNONYMS = {
    "scallion" : "onion",
    "green onion" : "onion",
    "spring onion" : "onion",
    "negi" : "onion",
    "根岸" : "onion",
    "ネギ" : "onion",
    "ねぎ" : "onion",
    "shoyu" : "soy sauce",
    "醬油" : "soy sauce",
    "しょうゆ" : "soy sauce",
    "ショウユ" : "soy sauce",
    "soya sauce" : "soy sauce",
    "miso paste" : "miso",
    "味噌" : "miso",
    "みそ" : "miso",
    "ミソ" : "miso"
}

def _normalize(s : str) -> str:
    s = (s or "").strip().lower()
    return SYNONYMS.get(s, s)

def _current_user():
    email = get_jwt_identity()
    if not email:
        return None
    return User.query.filter_by(email = email).first()

# --- CRUD OPERATIONS ---

# 1. Create Recipe
@recipes_bp.route("", methods = ["POST"])
@jwt_required()
def create_recipe():
    user = _current_user()
    if not user:
        return jsonify({"error" : "User Not Found"}), 404
    
    data = request.get_json() or {}
    title = data.get("title")
    instructions = data.get("instructions")
    ingredients = data.get("ingredients", [])

    if not title or not instructions:
        return jsonify({"error" : "Title and instruction are required"}), 400
    
    if ingredients is None:
        ingredients = []
    if not isinstance(ingredients, list):
        return jsonify({"error" : "ingredients must be a list"}), 400
    
    r = Recipe(
        user_id = user.id,
        title = title,
        description = data.get("description"),
        instructions = instructions,
        servings = data.get("servings", 1),
        cook_time_minutes = data.get("cook_time_minutes"),
        taste_profile = data.get("taste_profile"),
        is_child_friendly = bool(data.get("is_child_friendly", False)),
        cuisine_type = data.get("cuisine_type"),
        is_public = bool(data.get("is_public", False))
    )
    
    db.session.add(r)
    db.session.flush() 
    
    for ing in ingredients:
        if not isinstance(ing, dict):
            continue

        name = _normalize((ing.get("name") or "").strip())
        if not name:
            continue
        
        db.session.add(Ingredient(
                recipe_id = r.id,
                name = name,
                quantity = ing.get("quantity"),
                unit = ing.get("unit"),
        ))

    db.session.flush()

    cal = calculate_recipe_calories(r)
    r.total_calories = int(cal.get("total_kcal") or 0)

    db.session.commit()
    return jsonify({"message" : "Recipe created", "recipe_id" : r.id}), 201

# 2. List Recipes
@recipes_bp.route("", methods = ["GET"])
@jwt_required()
def list_recipes():
    user = _current_user()
    if not user:
        return jsonify({"error" : "User Not Found"}), 404
    
    search = request.args.get("search")
    ingredient = request.args.get("ingredient")
    query = Recipe.query.filter(
            or_(
            Recipe.user_id == user.id,
            Recipe.is_public == True
            )
    )

    if search:
        like = f"%{search}%"
        query = query.filter(
            or_(
                Recipe.title.ilike(like),
                Recipe.description.ilike(like)
            )
        )

    if ingredient:
        ilike_ing = f"%{ingredient}%"
        query = (
            query.join(Ingredient)
                .filter(Ingredient.name.ilike(ilike_ing))
                .distinct()
        )
    
    recipes = query.order_by(Recipe.id.desc()).all()
    return jsonify({
        "recipes" : [
            {
                "id" : r.id,
                "title" : r.title,
                "description" : r.description,
                "favourite_count" : r.favourite_count,
                "cuisine_type" : r.cuisine_type,
                "cook_time_minutes" : r.cook_time_minutes,
                "is_easy" : r.is_easy,
                "total_calories": r.total_calories,
                "is_public": r.is_public,
                "is_owner": (r.user_id == user.id)
            }
            for r in recipes
        ]
    }), 200

# 3. Get Single Recipe
@recipes_bp.route("/<int:recipe_id>", methods = ["GET"])
@jwt_required()
def get_recipe(recipe_id):
    user = _current_user()
    if not user:
        return jsonify({"error" : "User Not Found"}), 404
    
    recipe = Recipe.query.filter(
        Recipe.id == recipe_id,
        or_(
            Recipe.user_id == user.id,
            Recipe.is_public == True
            )
    ).first()

    if not recipe:
        return jsonify({"error" : "Recipe Not Found"}), 404
    
    cal = calculate_recipe_calories(recipe)

    ingredients = [
        {
            "id" : ing.id,
            "name" : ing.name,
            "quantity" : ing.quantity,
            "unit" : ing.unit,
            "calories" : ing.calories,
        }
        for ing in recipe.ingredients
    ]

    return jsonify({
        "id" : recipe.id,
        "title" : recipe.title,
        "description" : recipe.description,
        "instructions" : recipe.instructions,
        "servings" : recipe.servings,
        "cook_time_minutes" : recipe.cook_time_minutes,
        "is_easy" : recipe.is_easy,
        "total_calories" : recipe.total_calories,
        "taste_profile" : recipe.taste_profile,
        "cuisine_type" : recipe.cuisine_type,
        "is_public": recipe.is_public,
        "is_owner": (recipe.user_id == user.id),
        "calories": cal,
        "ingredients" : ingredients,
    }), 200

# 4. Update Recipe
@recipes_bp.route("/<int:recipe_id>", methods = ["PUT"])
@jwt_required()
def update_recipe(recipe_id):
    user = _current_user()
    if not user:
        return jsonify({"error" : "User Not Found"}), 404
    
    recipe = Recipe.query.filter_by(id = recipe_id, user_id = user.id).first()
    if not recipe:
        return jsonify({"error" : "Recipe Not Found"}), 404
    
    data = request.get_json() or {}

    for key in [
        "title", "description", "instructions", "servings",
        "cook_time_minutes",  "taste_profile", "cuisine_type"
    ]:
        if key in data:
            setattr(recipe, key, data[key])

    if "is_child_friendly" in data:
        recipe.is_child_friendly = bool(data["is_child_friendly"])

    if "is_public" in data:
        recipe.is_public = bool(data["is_public"])

    if "ingredients" in data:
        ingredients = data.get("ingredients")
        if ingredients is None:
            ingredients = []
        if not isinstance(ingredients, list):
            return jsonify({"error" : "ingredients must be a list"}), 400
        
        # clear old ingredients
        Ingredient.query.filter_by(recipe_id = recipe.id).delete()

        for ing in ingredients:
            if not isinstance(ing, dict):
                continue

            name = _normalize((ing.get("name") or "").strip())
            if not name:
                continue

            db.session.add(Ingredient(
                recipe_id = recipe.id,
                name = name,
                quantity = ing.get("quantity"),
                unit = ing.get("unit"),
            ))
    db.session.flush()
    
    cal = calculate_recipe_calories(recipe)
    recipe.total_calories = int(cal.get("total_kcal") or 0)
    
    db.session.commit()
    return jsonify({"message" : "Recipe updated"}), 200

# 5. Delete Recipe
@recipes_bp.route("/<int:recipe_id>", methods = ["DELETE"])
@jwt_required()
def delete_recipe(recipe_id):
    user = _current_user()
    if not user:
        return jsonify({"error" : "User Not Found"}), 404
    
    recipe = Recipe.query.filter_by(id = recipe_id, user_id = user.id).first()
    if not recipe:
        return jsonify({"error" : "Recipe Not Found"}), 404
    
    db.session.delete(recipe)
    db.session.commit()
    return jsonify({"message" : "Recipe deleted"}), 200
