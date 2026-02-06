import os
from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.services.auth_service import register_user, authenticate_user
from app.models import User
from app.extensions import db
from app.models.password_reset import PasswordResetToken
from app.utils.mailer import send_reset_email
from datetime import datetime

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password")
    username = (data.get("username") or "").strip()
    allergens = data.get("allergens")

    # Basic Validation
    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    # Call Service
    user, error = register_user(email, password, username, allergens)

    if error:
        return jsonify({"error": error}), 400

    # Create Token
    token = create_access_token(identity=user.email)
    
    # Return Token + User Info (Helpful for Frontend)
    return jsonify({
        "token": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "allergens": user.get_allergens()
        }
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password")

    # Call Service
    user = authenticate_user(email, password)

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401
    
    # Create Token
    token = create_access_token(identity=user.email)

    return jsonify({
        "token": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "allergens": user.get_allergens()
        }
    }), 200

@auth_bp.route("/forgot-password", methods=["POST", "OPTIONS"])
def forgot_password():
    if request.method == "OPTIONS":
        return jsonify({"ok": True}), 200

    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    if not email:
        return jsonify({"error": "Email required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({"message": "If email exists, a reset link has been sent."}), 200

    # Create and store reste token
    token_obj = PasswordResetToken.create(user.id)
    db.session.add(token_obj)
    db.session.commit()

    # build rset link (use env frontend ulr if set)
    frontend_base = os.getenv("FRONTEND_URL", "http://localhost:5173").rstrip("/")
    reset_link = f"{frontend_base}/reset-password?token={token_obj.token}"
    send_reset_email(user.email, reset_link)

    return jsonify({"message": "Reset link has been sent"}), 200

@auth_bp.route("/reset-password", methods=["POST"])
def reset_password():
    data = request.get_json(silent=True) or {}
    token = (data.get("token") or "").strip()
    new_password = data.get("password")

    if not token or not new_password:
        return jsonify({"error": "token and password are required"}), 400
    
    record = PasswordResetToken.query.filter_by(token = token, used = False).first()
    if not record or record.expires_at < datetime.utcnow():
        return jsonify({"error": "Invalid or expired token"}), 400
    
    user = User.query.get(record.user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    user.set_password(new_password)

    record.used = True
    db.session.commit()

    return jsonify({"message": "Password updated."}),200


@auth_bp.route("/protected", methods=["GET"])
@jwt_required()
def protected():
    current_user_email = get_jwt_identity()
    return jsonify({
        "message": "You are authorized!",
        "email": current_user_email
    }), 200
