import os
import cv2
import numpy as np
import tensorflow as tf

# -----------------------------
# Config
# -----------------------------
MODEL_PATH = "trained_model.h5"
CLASSES_TXT = os.path.join("food_dataset", "classes.txt")

IMG_SIZE = (224, 224)  # (W, H) for cv2.resize
MIN_AREA_RATIO = 0.08  # bbox must cover at least 8% of frame
MARGIN_RATIO = 0.12    # bbox expand margin
SMOOTH_ALPHA = 0.65    # higher => smoother box (0..1)

UNKNOWN_THRESHOLD = 0.60
UNKNOWN_MARGIN = 0.12

SHOW_DEBUG_MASK = False  # press 'd' to toggle


# -----------------------------
# Utilities
# -----------------------------
def load_class_names() -> list[str]:
    # Prefer classes.txt to keep exact output index order
    if os.path.exists(CLASSES_TXT):
        names = []
        with open(CLASSES_TXT, "r", encoding="utf-8") as f:
            for line in f:
                s = (line or "").strip()
                if not s or s.startswith("."):
                    continue
                names.append(s)
        return names

    # Fallback: infer from train folder (must match training order)
    train_dir = os.path.join("food_dataset", "train")
    if os.path.isdir(train_dir):
        dirs = sorted(
            d for d in os.listdir(train_dir)
            if os.path.isdir(os.path.join(train_dir, d)) and not d.startswith(".")
        )
        return dirs

    return []


def _clamp_bbox(x1, y1, x2, y2, w, h):
    x1 = max(0, min(w - 1, int(x1)))
    y1 = max(0, min(h - 1, int(y1)))
    x2 = max(1, min(w, int(x2)))
    y2 = max(1, min(h, int(y2)))
    if x2 <= x1:
        x2 = min(w, x1 + 1)
    if y2 <= y1:
        y2 = min(h, y1 + 1)
    return x1, y1, x2, y2


def _bbox_to_square(x1, y1, x2, y2, w, h):
    # Make bbox square to reduce distortion when resizing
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


def detect_food_bbox(frame_bgr: np.ndarray):
    """
    Robust heuristic detector:
    - Remove near-white background using HSV (low saturation & high brightness)
    - Morphology open/close to clean noise
    - Find largest contour and return bbox + area_ratio
    """
    h, w = frame_bgr.shape[:2]

    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
    hh, ss, vv = cv2.split(hsv)

    # Keep pixels that are "colored" or "not too bright"
    # This helps ignore white background/plate
    mask = ((ss > 15) | (vv < 190)).astype(np.uint8) * 255

    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None, mask

    cnt = max(contours, key=cv2.contourArea)
    area = float(cv2.contourArea(cnt))
    img_area = float(w * h)
    if img_area <= 1.0:
        return None, mask

    area_ratio = area / img_area
    if area_ratio < MIN_AREA_RATIO:
        # Too small => likely noise / not the main object
        return None, mask

    x, y, bw, bh = cv2.boundingRect(cnt)

    # Expand bbox margin
    mx = int(bw * MARGIN_RATIO)
    my = int(bh * MARGIN_RATIO)

    x1 = x - mx
    y1 = y - my
    x2 = x + bw + mx
    y2 = y + bh + my
    x1, y1, x2, y2 = _clamp_bbox(x1, y1, x2, y2, w, h)

    # Make bbox square for more stable resize
    x1, y1, x2, y2 = _bbox_to_square(x1, y1, x2, y2, w, h)

    return (x1, y1, x2, y2, area_ratio), mask


def smooth_bbox(prev, curr, alpha=SMOOTH_ALPHA):
    # Exponential smoothing to stabilize box movement
    if prev is None:
        return curr
    x1, y1, x2, y2, ar = curr
    px1, py1, px2, py2, par = prev
    sx1 = alpha * px1 + (1 - alpha) * x1
    sy1 = alpha * py1 + (1 - alpha) * y1
    sx2 = alpha * px2 + (1 - alpha) * x2
    sy2 = alpha * py2 + (1 - alpha) * y2
    sar = alpha * par + (1 - alpha) * ar
    return (int(sx1), int(sy1), int(sx2), int(sy2), float(sar))


def predict_from_roi(model, class_names, roi_bgr: np.ndarray):
    # BGR -> RGB
    roi_rgb = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2RGB)
    img = cv2.resize(roi_rgb, IMG_SIZE, interpolation=cv2.INTER_LINEAR)
    x = tf.expand_dims(img, 0)  # (1, 224, 224, 3)

    probs = model.predict(x, verbose=0)[0].astype(np.float64)
    probs = np.clip(probs, 0.0, 1.0)

    idx_sorted = probs.argsort()[::-1]
    top1 = int(idx_sorted[0])
    top2 = int(idx_sorted[1]) if len(idx_sorted) > 1 else top1

    conf1 = float(probs[top1])
    conf2 = float(probs[top2])
    margin = float(conf1 - conf2)

    is_unknown = (conf1 < UNKNOWN_THRESHOLD) or (margin < UNKNOWN_MARGIN)

    if is_unknown:
        return "unknown", conf1, margin
    return class_names[top1], conf1, margin


# -----------------------------
# Main
# -----------------------------
def main():
    global SHOW_DEBUG_MASK

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    print(f"Loading model: {MODEL_PATH}")
    model = tf.keras.models.load_model(MODEL_PATH, compile=False)

    class_names = load_class_names()
    if not class_names:
        raise RuntimeError("Class names not found. Check food_dataset/classes.txt")

    # Safety check: class count must match model output units
    num_classes = int(model.output_shape[-1])
    if len(class_names) != num_classes:
        raise RuntimeError(
            f"classes.txt lines({len(class_names)}) != model outputs({num_classes}). "
            "Fix classes.txt or retrain."
        )

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open camera (VideoCapture(0) failed)")

    prev_box = None

    print("Press 'q' to quit, 'd' to toggle mask debug.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        display = frame.copy()
        box, mask = detect_food_bbox(frame)

        if box is not None:
            box = smooth_bbox(prev_box, box)
            prev_box = box

            x1, y1, x2, y2, area_ratio = box
            roi = frame[y1:y2, x1:x2]

            label, conf, margin = predict_from_roi(model, class_names, roi)

            # Draw bbox
            cv2.rectangle(display, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # Draw label
            text = f"{label}  {conf*100:.1f}%  margin:{margin:.2f}  area:{area_ratio:.2f}"
            cv2.putText(display, text, (x1, max(30, y1 - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        else:
            prev_box = None
            cv2.putText(display, "Show only ONE food on plain background",
                        (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

        cv2.imshow("Food Classifier (HSV Detect)", display)

        if SHOW_DEBUG_MASK:
            cv2.imshow("DEBUG MASK", mask)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("d"):
            SHOW_DEBUG_MASK = not SHOW_DEBUG_MASK
            if not SHOW_DEBUG_MASK:
                try:
                    cv2.destroyWindow("DEBUG MASK")
                except Exception:
                    pass

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
