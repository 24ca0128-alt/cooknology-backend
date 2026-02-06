import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageSequence

IMG_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif")

def iter_files(root: str):
    for base, _, files in os.walk(root):  
      for f in files:
            if f.lower().endswith(IMG_EXTS):
                yield os.path.join(base, f)

def read_image_any(path: str):
    # 1) try opencv
    img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if img is not None:
        
        return img

    # 2) fallback pillow (handles GIF better)
    try:
        with Image.open(path) as im:
            if (im.format or "").upper() == "GIF":
                im = next(ImageSequence.Iterator(im))
            im = im.convert("RGBA")  # safe universal
            arr = np.array(im)       # RGBA
            # convert RGBA -> BGRA for OpenCV style
            arr = arr[:, :, [2, 1, 0, 3]]
            return arr
    except Exception:
        return None

def main():
    # python tools/clean_images_fix_format.py food_dataset/train food_dataset_clean/train jpg
    src_root = sys.argv[1] if len(sys.argv) >= 2 else "food_dataset/train"
    dst_root = sys.argv[2] if len(sys.argv) >= 3 else "food_dataset_clean/train"
    out_fmt  = sys.argv[3].lower() if len(sys.argv) >= 4 else "jpg"  # "jpg" or "png"

    if out_fmt not in {"jpg", "png"}:
        print("ERROR: out_fmt must be 'jpg' or 'png'")
        sys.exit(1)

    os.makedirs(dst_root, exist_ok=True)

    total = 0
    bad = 0
    seen = set()

    for path in iter_files(src_root):
        rel = os.path.relpath(path, src_root)
        stem = os.path.splitext(rel)[0]

        # prevent overwrite collisions (same stem from different ext)
        key = stem.lower()
        if key in seen:
            stem = stem + "__dup"
        seen.add(key)

        out_path = os.path.join(dst_root, stem + f".{out_fmt}")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)

        img = read_image_any(path)
        if img is None:
            bad += 1
            continue

        # If BGRA, drop alpha for JPG
        if out_fmt == "jpg":
            if len(img.shape) == 3 and img.shape[2] == 4:
                img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            ok = cv2.imwrite(out_path, img, [int(cv2.IMWRITE_JPEG_QUALITY), 95])
        else:
            ok = cv2.imwrite(out_path, img)

        if ok:
            total += 1
            if total % 500 == 0:
                print(f"Processed {total} images...")
        else:
            bad += 1

    print(f"\nDONE ✅ wrote: {total} images")
    print(f"Unreadable/skipped: {bad}")

if __name__ == "__main__":
    main()
