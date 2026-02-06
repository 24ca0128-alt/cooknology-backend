from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models import User, Recipe, History

history_bp = Blueprint("history", __name__)

def _current_user():
    email = get_jwt_identity()
    return User.query.filter_by(email = email).first()

# add history
@history_bp.route("", methods = ["POST"])
@jwt_required()
def add_history():
    user = _current_user()
    if not user:
        return jsonify({"error": "User Not Found"}), 404
    
    data = request.get_json() or {}
    recipe_id = data.get("recipe_id")
    if not recipe_id:
        return jsonify({"error": "recipe_id is required"}), 400
    
    recipe = Recipe.query.get(recipe_id)

    SYSTEM_USER_ID = 6

    if not recipe:
        return jsonify({"error" : "Recipe Not Found"}), 404
    
    if recipe.user_id != user.id and recipe.user_id != SYSTEM_USER_ID:
        return jsonify({"error" : "Recipe Not Found"}), 404
    
    h = History(
        user_id = user.id,
        recipe_id = recipe.id,
        rating =  data.get("rating"),
        note = data.get("note"),
    )
    db.session.add(h)
    db.session.commit()

    return jsonify({"message": "History added", "history_id": h.id}), 201

@history_bp.route("", methods = ["GET"])
@jwt_required()
def list_history():
    user = _current_user()
    if not user:
        return jsonify({"error": "User Not Found"}), 404
    
    histories = (
        History.query
        .filter_by(user_id = user.id)
        .order_by(History.cooked_at.desc())
        .all()
    )

    results = []
    for h in histories:
        # saftey check 
        # if Recipe has been deleted in DB and left in history
        # h.recipe may be None that's why need to check
        if not h.recipe:
            continue

        results.append({
            "history_id" : h.id,
            "recipe_id" : h.recipe.id,
            "title" : h.recipe.title,
            "cooked_at" : h.cooked_at.isoformat(),
            "rating" : h.rating,
            "note" : h.note,
            "image_url" : h.recipe.image_file if hasattr(h.recipe, 'image_file') else None
        })
    
    return jsonify({"history" : results}), 200