import os
import sys
from PIL import Image

SRC = sys.argv[1]
DST = sys.argv[2]
QUALITY = 92

def to_rgb(img):
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        bg = Image.new("RGB", img.size, (255, 255, 255))
        bg.paste(img, mask=img.split()[-1])
        return bg
    return img.convert("RGB")

count = 0
for z in sorted(os.listdir(SRC)):
    zdir = os.path.join(SRC, z)
    if not os.path.isdir(zdir):
        continue
    for f in os.listdir(zdir):
        if not f.lower().endswith(".webp"):
            continue
        x, y = f[:-5].split("-")
        out_dir = os.path.join(DST, z, x)
        os.makedirs(out_dir, exist_ok=True)
        with Image.open(os.path.join(zdir, f)) as img:
            to_rgb(img).save(os.path.join(out_dir, f"{y}.jpg"), "JPEG", quality=QUALITY)
        count += 1

print(f"Converted {count} tiles from {SRC} to {DST}")