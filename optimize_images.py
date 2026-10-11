# optimize_images.py
# Run from the website folder (the one containing index.html and photos/).
# Requires Pillow:  pip install pillow
# Usage:            python optimize_images.py

from pathlib import Path
from PIL import Image, ImageOps

# Output folder. Originals are only read, never written.
OUT = Path("optimized")

# Recognized input extensions (compared in lowercase).
EXTS = {".jpg", ".jpeg"}

# Running totals (bytes) for the size report at the end.
total_before = 0
total_after = 0


def convert(src, dst, box, quality, grayscale=False):
    """Resize src to fit within box (width, height), save as WebP at dst."""
    global total_before, total_after

    with Image.open(src) as im:
        # Apply the camera's rotation flag so phone photos are not sideways
        # (rotation metadata is lost when the file is re-saved).
        im = ImageOps.exif_transpose(im)

        # Optional grayscale conversion (used for the index.html background).
        if grayscale:
            im = ImageOps.grayscale(im)

        # WebP export expects RGB; this also normalizes grayscale and CMYK.
        im = im.convert("RGB")

        # thumbnail() preserves aspect ratio and only ever shrinks the image.
        im.thumbnail(box)

        # Create the destination folder if needed, then save.
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, "WEBP", quality=quality, method=6)

    # Record sizes for the report.
    total_before += src.stat().st_size
    total_after += dst.stat().st_size
    print(f"{src.name} -> {dst}")


# ---- 1. Field photos: one small thumbnail and one large version each ----
for src in sorted(Path("photos").iterdir()):
    if src.suffix.lower() in EXTS:
        # Thumbnail for the grid (800 px bounding box, 2x for high-DPI screens).
        convert(src, OUT / "photos" / "thumbs" / f"{src.stem}.webp", (800, 800), 75)
        # Larger version for the lightbox (2000 px bounding box).
        convert(src, OUT / "photos" / "full" / f"{src.stem}.webp", (2000, 2000), 80)

# ---- 2. Page images in the site root ----
# Homepage portrait and Research banner: 1800 px wide is sufficient.
convert(Path("Grant_capitol_reef.jpg"), OUT / "Grant_capitol_reef.webp", (1800, 1800), 80)
convert(Path("itata_bridge.jpg"), OUT / "itata_bridge.webp", (1800, 1800), 80)

# Homepage background: grayscale is baked in, so the CSS filter can be removed.
# Lower quality is acceptable because it is displayed at 20 % opacity.
convert(Path("maipo.jpeg"), OUT / "maipo.webp", (1600, 1600), 60, grayscale=True)

# ---- 3. Size report ----
print(f"\nBefore: {total_before / 1e6:.1f} MB (counts originals once per output)")
print(f"After:  {total_after / 1e6:.1f} MB")
