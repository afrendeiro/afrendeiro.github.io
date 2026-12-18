# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""Crop me.jpg to a head-and-shoulders square portrait for the homepage (me_portrait.webp).

Usage: uv run --script scripts/make_portrait.py
The crop box is in fractions of the original image, so it survives a resized source.
"""

from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "me.jpg"
DST = ROOT / "me_portrait.webp"

# left, top, right (fractions of width), top as fraction of height; the box is square
LEFT, TOP, RIGHT = 0.10, 0.035, 0.90
SIZE = 600  # output px (square); displayed at <= 220 px, so 2x for retina is plenty


def main() -> None:
    im = ImageOps.exif_transpose(Image.open(SRC)).convert("RGB")
    w, h = im.size
    side = round((RIGHT - LEFT) * w)
    left, top = round(LEFT * w), round(TOP * h)
    crop = im.crop((left, top, left + side, top + side)).resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    crop.save(DST, "WEBP", quality=82, method=6)
    print(f"{DST.name}: {SIZE}x{SIZE}, {DST.stat().st_size / 1024:.0f} KiB")


if __name__ == "__main__":
    main()
