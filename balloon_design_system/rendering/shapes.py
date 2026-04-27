"""Primitive drawing functions for balloon units."""

from __future__ import annotations

from PIL import Image, ImageDraw


def draw_circle(
    draw: ImageDraw.ImageDraw,
    center: tuple[float, float],
    radius: float,
    fill: str,
    outline: str = "#222222",
    width: int = 3,
) -> None:
    """Draw a circular balloon marker."""

    x, y = center
    draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=fill, outline=outline, width=width)


def draw_rotated_link(
    image: Image.Image,
    center: tuple[float, float],
    size: tuple[int, int],
    rotation_degrees: float,
    fill: str,
    outline: str = "#222222",
    outline_width: int = 3,
) -> None:
    """Draw a rotated capsule-like q-link balloon."""

    shape_width, height = size
    local = Image.new("RGBA", (shape_width + 8, height + 8), (255, 255, 255, 0))
    local_draw = ImageDraw.Draw(local)
    local_draw.rounded_rectangle(
        (4, 4, shape_width + 4, height + 4),
        radius=height // 2,
        fill=fill,
        outline=outline,
        width=outline_width,
    )
    rotated = local.rotate(rotation_degrees, expand=True)
    x = int(center[0] - rotated.width / 2)
    y = int(center[1] - rotated.height / 2)
    image.paste(rotated, (x, y), rotated)
