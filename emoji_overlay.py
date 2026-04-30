from __future__ import annotations

from pathlib import Path
from typing import Iterable, Tuple

from PIL import Image, ImageDraw, ImageFont

FaceBox = Tuple[int, int, int, int]


def _placeholder_emoji(text: str = "😊", size: int = 256) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse((0, 0, size - 1, size - 1), fill=(255, 222, 89, 235), outline=(230, 180, 60, 255), width=max(2, size // 64))

    font_size = int(size * 0.58)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", font_size)
    except OSError:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((size - tw) / 2, (size - th) / 2 - size * 0.06), text, fill=(30, 30, 30, 255), font=font)
    return img


def load_emoji_image(emoji_path: str | Path | None, fallback_char: str = "😊") -> Image.Image:
    if emoji_path is not None:
        p = Path(emoji_path)
        if p.exists() and p.is_file():
            return Image.open(p).convert("RGBA")
    return _placeholder_emoji(fallback_char)


def overlay_emoji(
    base_image: Image.Image,
    face_boxes: Iterable[FaceBox],
    emoji_image: Image.Image,
    scale: float = 1.25,
) -> Image.Image:
    """Overlay emoji on detected faces and return a new RGBA image."""
    result = base_image.convert("RGBA").copy()
    emoji_rgba = emoji_image.convert("RGBA")

    for x, y, w, h in face_boxes:
        target_w = max(1, int(w * scale))
        target_h = max(1, int(h * scale))
        resized = emoji_rgba.resize((target_w, target_h), Image.Resampling.LANCZOS)

        cx = x + w // 2
        cy = y + h // 2
        px = cx - target_w // 2
        py = cy - target_h // 2

        result.paste(resized, (px, py), resized)

    return result
