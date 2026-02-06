import os
import base64
import numpy as np
import cv2
import traceback
from threading import Lock
from flask import current_app
from tensorflow.keras.models import load_model

# -----------------------------
# Global State
# -----------------------------
_MODEL = None
_CLASSES = []
_LOCK = Lock()

# Default values (will be overridden by Config/.env if present)
DEFAULT_UNKNOWN_THRESHOLD = 0.60  # below this -> treat as unknown

# IMPORTANT:
# Your training script did NOT divide by 255 explicitly.
# Many TF EfficientNet pipelines internally handle preprocessing.
# To avoid double-scaling issues, keep this False by default.
DEFAULT_USE_RESCALE_255 = False


# -----------------------------
# Label Canonicalization
# -----------------------------
def canonicalize_label(raw_label: str) -> str:
    """
    Convert raw class labels into stable search keys.
    Keep it simple: return ingredient-like words used in DB.
    """
    x = (raw_label or "").strip().lower()
    if not x:
        return "unknown"

    # Ignore junk
    if x in {".ipynb_checkpoints", ".ds_store"}:
        return "unknown"

    # Clean common prefixes
    if x.startswith("resized_"):
        x = x[len("resized_"):]

    # Normalize separators
    x = x.replace("_", " ").strip()

    # Fix known typos
    x = x.replace("cabbgae", "cabbage")
    x = x.replace("peman", "piman")

    # Map romaji/aliases to English keys (adjust to your dataset)
    label_map = {
        "tamanegi": "onion",
        "ninjin": "carrot",
        "kyuuri": "cucumber",
        "jyakaimo": "potato",
        "kinoko": "mushroom",
        "ebi": "shrimp",
        "gyuuniku": "beef",
        "shake": "salmon",
        "saba": "mackerel",
        "hokke": "fish",
        "daikon": "daikon",
        "piman": "bell pepper",
        "cabbage": "cabbage",
        "butabara": "pork",
        "butarosu": "pork",
        "momo": "chicken",
        "chicken wings": "chicken",
        "chickenbreast": "chicken",
        "chickenheart": "chicken",
        "feet": "chicken",
        "skin": "chicken",
        "neck": "chicken",
    }

    # If label starts with chicken..., collapse to "chicken"
    if x.startswith("chicken"):
        return "chicken"

    return label_map.get(x, x)


# -----------------------------
# Helper: Bounding Box Logic
# -----------------------------
def _clamp_bbox(x1, y1, x2, y2, w, h):
    x1 = max(0, min(w - 1, int(x1)))
    y1 = max(0, min(h - 1, int(y1)))
    x2 = max(1, min(w, int(x2)))
    y2 = max(1, min(h, int(y2)))
    return x1, y1, x2, y2


def _bbox_to_square(x1, y1, x2, y2, w, h):
    bw = x2 - x1
    bh = y2 - y1
    side = max(bw, bh)
    cx = x1 + bw / 2.0
    cy = y1 + bh / 2.0
    nx1 = cx - side / 2.0
    ny1 = cy - side / 2.0
    nx2 = cx + side / 2.0
    ny2 = cy + side / 2.0
    return _clamp_bbox(nx1, ny1, nx2, ny2, w, h)


def detect_food_bbox(frame_bgr):
    """
    Very simple ROI detector (not YOLO).
    Returns: (roi_bgr, found_bbox_bool, [x1,y1,x2,y2])
    """
    h, w = frame_bgr.shape[:2]

    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
    _, ss, vv = cv2.split(hsv)

    # Heuristic mask: "colorful or dark" areas
    mask = ((ss > 15) | (vv < 190)).astype(np.uint8) * 255
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return frame_bgr, False, [0, 0, w, h]

    cnt = max(contours, key=cv2.contourArea)
    area = float(cv2.contourArea(cnt))
    img_area = float(w * h) if (w * h) > 0 else 1.0

    # Too small => not reliable
    min_ratio = float(current_app.config.get("FOOD_MIN_OBJECT_AREA_RATIO", 0.08))
    if (area / img_area) < min_ratio:
        return frame_bgr, False, [0, 0, w, h]

    x, y, bw, bh = cv2.boundingRect(cnt)

    # add margin
    margin = float(current_app.config.get("FOOD_MARGIN_THRESHOLD", 0.12))
    mx = int(bw * margin)
    my = int(bh * margin)

    x1, y1, x2, y2 = _clamp_bbox(x - mx, y - my, x + bw + mx, y + bh + my, w, h)
    x1, y1, x2, y2 = _bbox_to_square(x1, y1, x2, y2, w, h)

    roi = frame_bgr[y1:y2, x1:x2]
    return roi, True, [x1, y1, x2, y2]


def _parse_class_line(line: str) -> str:
    """
    Supports:
      - "apple"
      - "0 apple"
      - "12 ramen"
    """
    s = (line or "").strip()
    if not s:
        return ""
    parts = s.split(" ", 1)
    if len(parts) == 2 and parts[0].isdigit():
        return parts[1].strip()
    return s


def _load_resources():
    """
    Load classes.txt and trained_model.h5 once.
    Also validates that classes count matches model outputs.
    """
    global _MODEL, _CLASSES

    with _LOCK:
        # Load class list
        if not _CLASSES:
            classes_path = os.path.join(current_app.root_path, "ai", "classes.txt")
            if os.path.exists(classes_path):
                with open(classes_path, "r", encoding="utf-8") as f:
                    tmp = []
                    for line in f:
                        name = _parse_class_line(line)
                        if name and not name.startswith("."):
                            tmp.append(name)
                    _CLASSES = tmp

        # Load model
        if _MODEL is None:
            model_path = os.path.join(current_app.root_path, "ai", "trained_model.h5")
            if os.path.exists(model_path):
                _MODEL = load_model(model_path, compile=False)

        # Debug logs (helps you confirm resources loaded correctly)
        try:
            current_app.logger.info(f"AI: classes loaded = {len(_CLASSES)}")
            if _MODEL is not None:
                current_app.logger.info(f"AI: model output units = {int(_MODEL.output_shape[-1])}")
            else:
                current_app.logger.warning("AI: model is None (failed to load).")
        except Exception:
            pass

        # Safety check (prevents label shift)
        if _MODEL is not None and _CLASSES:
            try:
                out_units = int(_MODEL.output_shape[-1])
                if len(_CLASSES) != out_units:
                    current_app.logger.error(
                        f"AI ERROR: classes.txt lines ({len(_CLASSES)}) != model output units ({out_units}). "
                        "This causes label mismatch. Fix classes.txt or retrain."
                    )
                    # Disable model to avoid wrong predictions
                    _MODEL = None
            except Exception:
                current_app.logger.warning("AI: Could not validate model output vs classes length.")


def predict_food_from_image(base64_string: str) -> dict:
    """
    Returns:
      {
        "label": str | None,
        "raw_label": str | None,
        "confidence": float,
        "bbox": [x1,y1,x2,y2] | None,
        "image_w": int | None,
        "image_h": int | None,
        "is_unknown": bool
      }
    """
    global _MODEL

    if _MODEL is None:
        _load_resources()

    if _MODEL is None:
        return {
            "label": None,
            "raw_label": None,
            "confidence": 0.0,
            "bbox": None,
            "image_w": None,
            "image_h": None,
            "is_unknown": True
        }

    try:
        if not base64_string:
            return {
                "label": None,
                "raw_label": None,
                "confidence": 0.0,
                "bbox": None,
                "image_w": None,
                "image_h": None,
                "is_unknown": True
            }

        # Support "data:image/png;base64,...."
        if "," in base64_string:
            base64_string = base64_string.split(",", 1)[1]

        img_data = base64.b64decode(base64_string)
        np_arr = np.frombuffer(img_data, np.uint8)
        image_bgr = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        if image_bgr is None:
            return {
                "label": None,
                "raw_label": None,
                "confidence": 0.0,
                "bbox": None,
                "image_w": None,
                "image_h": None,
                "is_unknown": True
            }

        image_h, image_w = image_bgr.shape[:2]
        cropped_bgr, found_bbox, bbox_coords = detect_food_bbox(image_bgr)

        # Prepare model input
        image_rgb = cv2.cvtColor(cropped_bgr, cv2.COLOR_BGR2RGB)
        resized = cv2.resize(image_rgb, (224, 224), interpolation=cv2.INTER_LINEAR).astype(np.float32)

        # Read settings from Config/.env if available
        use_rescale = bool(current_app.config.get("USE_RESCALE_255", DEFAULT_USE_RESCALE_255))
        unknown_threshold = float(current_app.config.get("FOOD_UNKNOWN_THRESHOLD", DEFAULT_UNKNOWN_THRESHOLD))

        # IMPORTANT: avoid double-scaling issues
        if use_rescale:
            resized = resized / 255.0

        input_tensor = np.expand_dims(resized, axis=0)  # (1,224,224,3)

        preds = _MODEL.predict(input_tensor, verbose=0)
        class_idx = int(np.argmax(preds[0]))
        confidence = float(preds[0][class_idx])

        raw_label = None
        if 0 <= class_idx < len(_CLASSES):
            raw_label = _CLASSES[class_idx]

        # Unknown handling
        is_unknown = (raw_label is None) or (confidence < unknown_threshold)
        if is_unknown:
            return {
                "label": None,
                "raw_label": raw_label,
                "confidence": confidence,
                "bbox": bbox_coords if found_bbox else None,
                "image_w": image_w,
                "image_h": image_h,
                "is_unknown": True
            }

        label = canonicalize_label(raw_label)

        return {
            "label": label,
            "raw_label": raw_label,
            "confidence": confidence,
            "bbox": bbox_coords if found_bbox else None,
            "image_w": image_w,
            "image_h": image_h,
            "is_unknown": False
        }

    except Exception:
        traceback.print_exc()
        return {
            "label": None,
            "raw_label": None,
            "confidence": 0.0,
            "bbox": None,
            "image_w": None,
            "image_h": None,
            "is_unknown": True
        }
