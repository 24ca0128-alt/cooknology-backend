from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models import User, Recipe, FavoriteRecipe

favourites_bp = Blueprint("favourites", __name__)

SYSTEM_USER_ID = 6

def _current_user():
    email = get_jwt_identity()
    return User.query.filter_by(email=email).first()

@favourites_bp.route("", methods=["POST"])
@jwt_required()
def add_favourite():
    user = _current_user()
    if not user:
        return jsonify({"error": "User Not Found"}), 404

    data = request.get_json() or {}
    recipe_id = data.get("recipe_id")
    if not recipe_id:
        return jsonify({"error": "recipe_id is required"}), 400

    # Use session.get for SQLAlchemy 2.x style
    recipe = db.session.get(Recipe, recipe_id)
    if not recipe:
        return jsonify({"error": "Recipe Not Found"}), 404

    # Allow: own recipes OR system recipes OR public recipes
    if recipe.user_id != user.id and recipe.user_id != SYSTEM_USER_ID and not recipe.is_public:
        return jsonify({"error": "Recipe Not Found"}), 404

    exists = FavoriteRecipe.query.filter_by(user_id=user.id, recipe_id=recipe.id).first()
    if exists:
        return jsonify({"message": "Already in Favourites"}), 200

    fav = FavoriteRecipe(user_id=user.id, recipe_id=recipe.id)
    db.session.add(fav)
    db.session.commit()

    return jsonify({"message": "Added to Favourites", "favourite_id": fav.id}), 201


@favourites_bp.route("/<int:fav_id>", methods=["DELETE"])
@jwt_required()
def remove_favourite(fav_id):
    user = _current_user()
    if not user:
        return jsonify({"error": "User Not Found"}), 404

    fav = FavoriteRecipe.query.filter_by(id=fav_id, user_id=user.id).first()
    if not fav:
        return jsonify({"error": "Favourite not Found"}), 404

    db.session.delete(fav)
    db.session.commit()
    return jsonify({"message": "Removed from Favourites"}), 200
