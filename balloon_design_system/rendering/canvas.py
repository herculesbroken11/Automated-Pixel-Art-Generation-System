"""Canvas helpers for Pillow rendering."""

from __future__ import annotations

from PIL import Image, ImageDraw


def create_canvas(width: int, height: int, background: str = "white") -> tuple[Image.Image, ImageDraw.ImageDraw]:
    """Create an RGB image and drawing context."""

    image = Image.new("RGB", (width, height), background)
    return image, ImageDraw.Draw(image)
