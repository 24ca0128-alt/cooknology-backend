from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

vision_bp = Blueprint("vision", __name__)


@vision_bp.route("/detect", methods=["OPTIONS"])
def detect_options():
    return ("", 204)


@vision_bp.route("/detect", methods=["POST"])
@jwt_required()
def detect():
    data = request.get_json(silent=True) or {}
    image_data = data.get("image") or data.get("frame")

    if not image_data:
        return jsonify({"error": "image is required"}), 400

    try:
        from app.services.ai_service import predict_food_from_image
    except Exception:
        return jsonify({"error": "AI model unavailable"}), 503

    ai_meta = predict_food_from_image(image_data) or {}

    bbox = ai_meta.get("bbox")
    img_w = ai_meta.get("image_w")
    img_h = ai_meta.get("image_h")

    detections = []
    if bbox and img_w and img_h:
        x1, y1, x2, y2 = bbox
        bw = max(1, x2 - x1)
        bh = max(1, y2 - y1)

        detections.append(
            {
                "label": ai_meta.get("label") or ("Unknown" if ai_meta.get("is_unknown") else None),
                "score": float(ai_meta.get("confidence") or 0.0),
                "is_unknown": bool(ai_meta.get("is_unknown")),
                "bbox": {
                    "x": float(x1) / float(img_w),
                    "y": float(y1) / float(img_h),
                    "w": float(bw) / float(img_w),
                    "h": float(bh) / float(img_h),
                },
            }
        )

    return jsonify({"detections": detections, "meta": {"ai": ai_meta}}), 200
