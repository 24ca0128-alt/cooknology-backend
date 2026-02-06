# tools/predict_food_cli.py
import argparse
import os
import numpy as np
import tensorflow as tf
import cv2
from tensorflow.keras.models import load_model


def load_classes(path: str) -> list[str]:
    names = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = (line or "").strip()
            if not s or s.startswith("."):
                continue
            names.append(s)
    return names


def preprocess_resize(image_path: str, size=(224, 224)) -> tf.Tensor:
    """
    SAME as image_dataset_from_directory(image_size=(224,224)):
    resize to fixed size (no padding)
    """
    bgr = cv2.imread(image_path)
    if bgr is None:
        raise ValueError("cv2.imread failed")
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    rgb = cv2.resize(rgb, (size[1], size[0]), interpolation=cv2.INTER_LINEAR)
    x = rgb.astype(np.float32)
    x = np.expand_dims(x, axis=0)
    return tf.convert_to_tensor(x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--classes", required=True)
    ap.add_argument("--image", required=True)
    ap.add_argument("--threshold", type=float, default=0.75)
    ap.add_argument("--margin", type=float, default=0.12)
    args = ap.parse_args()

    if not os.path.exists(args.model):
        raise FileNotFoundError(args.model)
    if not os.path.exists(args.classes):
        raise FileNotFoundError(args.classes)
    if not os.path.exists(args.image):
        raise FileNotFoundError(args.image)

    model = load_model(args.model, compile=False)
    classes = load_classes(args.classes)

    num_classes = int(model.output_shape[-1])
    if len(classes) != num_classes:
        raise ValueError(f"classes.txt({len(classes)}) != model outputs({num_classes})")

    x = preprocess_resize(args.image, (224, 224))
    probs = model.predict(x, verbose=0)[0].astype(np.float64)

    idx_sorted = probs.argsort()[::-1]
    top1 = int(idx_sorted[0])
    top2 = int(idx_sorted[1]) if len(idx_sorted) > 1 else top1

    conf1 = float(probs[top1])
    conf2 = float(probs[top2])
    margin = conf1 - conf2

    is_unknown = (conf1 < args.threshold) or (margin < args.margin)

    if is_unknown:
        print("RESULT: unknown")
    else:
        print("RESULT:", classes[top1])

    print("conf1:", conf1)
    print("margin:", margin)
    print("\nTOP5:")
    for i in idx_sorted[:5]:
        i = int(i)
        print(f"- {classes[i]:20s}  {float(probs[i]):.4f}")


if __name__ == "__main__":
    main()
