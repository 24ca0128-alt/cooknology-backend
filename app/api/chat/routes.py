import traceback
from datetime import datetime

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models import User
from app.models.chat_models import ChatConversation, ChatMessage
from app.services.chat_service import process_chat_request

chat_bp = Blueprint("chat", __name__)


def _get_user():
    current_email = get_jwt_identity()
    return User.query.filter_by(email=current_email).first()


def _conv_to_dict(c: ChatConversation):
    return {
        "id": c.id,  # English comment: UUID string
        "title": c.title or "New chat",
        "is_favourite": bool(getattr(c, "is_favourite", False)),
        "updated_at": c.updated_at.isoformat() if getattr(c, "updated_at", None) else None,
        "created_at": c.created_at.isoformat() if getattr(c, "created_at", None) else None,
    }


def _touch_updated_at(conv: ChatConversation):
    if hasattr(conv, "updated_at"):
        conv.updated_at = datetime.utcnow()


def _parse_bool(value) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "y", "on"}
    return False


@chat_bp.route("", methods=["POST"])
@jwt_required()
def chat():
    try:
        user = _get_user()
        if not user:
            return jsonify({"error": "User not found"}), 404

        data = request.get_json(silent=True) or {}
        user_message = (data.get("message") or "").strip()
        image_data = data.get("image")

        # English comment: frontend sends base64 only, but support data URL too
        if isinstance(image_data, str) and image_data.startswith("data:") and "," in image_data:
            image_data = image_data.split(",", 1)[1]

        raw_conv_id = (data.get("conversation_id") or "").strip()
        requested_lang = (data.get("lang") or "").strip().lower()
        raw_diet = data.get("diet_mode")
        diet_mode = "diet" if str(raw_diet).strip().lower() in {"diet", "low", "true", "1", "yes", "on"} else "any"
        analytics_mode = _parse_bool(data.get("analytics_mode"))

        offset = data.get("offset")
        try:
            offset = int(offset) if offset is not None else None
            if offset is not None and offset < 0:
                offset = 0
        except (TypeError, ValueError):
            offset = None

        if not user_message and not image_data:
            return jsonify({"error": "message or image is required."}), 400

        # 1) Ensure conversation exists (UUID string)
        conv = None

        if raw_conv_id:
            conv = ChatConversation.query.filter_by(id=raw_conv_id, user_id=user.id).first()

        if not conv:
            conv = ChatConversation(user_id=user.id, title=None)
            db.session.add(conv)
            db.session.commit()

        conv_id = conv.id

        # 2) Save user message
        user_msg_row = ChatMessage(
            conversation_id=conv_id,
            user_id=user.id,
            sender="user",
            text=user_message if user_message else None,
        )
        db.session.add(user_msg_row)
        _touch_updated_at(conv)
        db.session.add(conv)
        db.session.commit()

        # 3) Call brain
        response_data = process_chat_request(
            user_id=user.id,
            user_message=user_message,
            image_data=image_data,
            offset=offset,
            diet_mode=diet_mode,
            analytics_mode=analytics_mode,
            user_allergens=user.get_allergens(),
        )

        # 4) Extract reply text
        bot_text = None
        ai_label = None
        ai_conf = None

        if isinstance(response_data, dict):
            bot_text = response_data.get("reply")
            meta = response_data.get("meta") or {}
            ai = meta.get("ai") or {}
            ai_label = ai.get("label") or None
            ai_conf = ai.get("confidence")
            meta["requested_lang"] = requested_lang
            response_data["meta"] = meta
        else:
            bot_text = str(response_data)

        # 5) Save assistant reply
        bot_msg_row = ChatMessage(
            conversation_id=conv_id,
            user_id=user.id,
            sender="assistant",
            text=bot_text,
            ai_label=ai_label,
            ai_confidence=float(ai_conf) if ai_conf is not None else None,
        )
        db.session.add(bot_msg_row)

        # English comment: set title on first user message
        if not conv.title and user_message:
            conv.title = user_message[:80]

        _touch_updated_at(conv)
        db.session.add(conv)
        db.session.commit()

        # 6) Return
        if isinstance(response_data, dict):
            response_data["conversation_id"] = conv_id
            return jsonify(response_data), 200

        return jsonify({"reply": bot_text, "conversation_id": conv_id}), 200

    except Exception:
        db.session.rollback()
        print("ROUTE ERROR:", traceback.format_exc())
        return jsonify({"error": "Internal Server Error"}), 500


# -----------------------------
# Conversations CRUD
# -----------------------------
@chat_bp.route("/conversations", methods=["OPTIONS"])
def conversations_options():
    return ("", 204)


@chat_bp.route("/conversations", methods=["GET"])
@jwt_required()
def list_conversations():
    user = _get_user()
    if not user:
        return jsonify({"error": "User not found"}), 404

    q = ChatConversation.query.filter_by(user_id=user.id)

    if hasattr(ChatConversation, "updated_at"):
        q = q.order_by(ChatConversation.updated_at.desc())
    else:
        q = q.order_by(ChatConversation.created_at.desc())

    convs = q.limit(50).all()
    return jsonify({"conversations": [_conv_to_dict(c) for c in convs]}), 200


@chat_bp.route("/conversations/<string:conv_id>/messages", methods=["OPTIONS"])
def conv_messages_options(conv_id):
    return ("", 204)


@chat_bp.route("/conversations/<string:conv_id>/messages", methods=["GET"])
@jwt_required()
def conv_messages_get(conv_id: str):
    user = _get_user()
    if not user:
        return jsonify({"error": "User not found"}), 404

    conv = ChatConversation.query.filter_by(id=conv_id, user_id=user.id).first()
    if not conv:
        return jsonify({"error": "Conversation not found"}), 404

    rows = (
        ChatMessage.query
        .filter_by(conversation_id=conv_id, user_id=user.id)
        .order_by(ChatMessage.id.asc())
        .limit(500)
        .all()
    )

    msgs = []
    for r in rows:
        msgs.append({
            "id": r.id,
            "sender": r.sender,
            "text": r.text,
            "created_at": r.created_at.isoformat() if r.created_at else None,
            "ai_label": r.ai_label,
            "ai_confidence": r.ai_confidence,
        })

    return jsonify({"messages": msgs}), 200

@chat_bp.route("/conversations/<string:conv_id>", methods=["DELETE"])
@jwt_required()
def delete_conversation(conv_id: str):
    try:
        user = _get_user()
        if not user:
            return jsonify({"error": "User not found"}), 404

        conv = ChatConversation.query.filter_by(id=conv_id, user_id=user.id).first()
        if not conv:
            return jsonify({"error": "Conversation not found"}), 404

        # delete messages first
        ChatMessage.query.filter_by(conversation_id=conv_id, user_id=user.id).delete()

        db.session.delete(conv)
        db.session.commit()

        return jsonify({"ok": True}), 200

    except Exception:
        db.session.rollback()
        print("DELETE CONV ERROR:", traceback.format_exc())
        return jsonify({"error": "Internal Server Error"}), 500
    
    
@chat_bp.route("/conversations/<string:conv_id>", methods=["PATCH"])
@jwt_required()
def update_conversation(conv_id: str):
    try:
        user = _get_user()
        if not user:
            return jsonify({"error": "User not found"}), 404

        conv = ChatConversation.query.filter_by(id=conv_id, user_id=user.id).first()
        if not conv:
            return jsonify({"error": "Conversation not found"}), 404

        data = request.get_json(silent=True) or {}
        if "title" in data:
            t = (data.get("title") or "").strip()
            conv.title = t if t else None

        _touch_updated_at(conv)
        db.session.add(conv)
        db.session.commit()

        return jsonify({"conversation": _conv_to_dict(conv)}), 200

    except Exception:
        db.session.rollback()
        print("UPDATE CONV ERROR:", traceback.format_exc())
        return jsonify({"error": "Internal Server Error"}), 500

