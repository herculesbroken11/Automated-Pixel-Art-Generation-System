"""Shared layout geometry and unit drawing helpers."""

from __future__ import annotations

from dataclasses import dataclass

from PIL import Image, ImageDraw, ImageFont

from core.enums import ShapeType, UnitType
from core.models import BalloonUnit, ColorDefinition, DesignProject, SizeDefinition
from rendering.canvas import create_canvas
from rendering.shapes import draw_circle, draw_rotated_link


@dataclass(frozen=True)
class RenderContext:
    """Computed state shared by image renderers."""

    image: Image.Image
    draw: ImageDraw.ImageDraw
    colors: dict[str, ColorDefinition]
    sizes: dict[str, SizeDefinition]
    cell_px: int
    margin: int
    origin_x: int
    origin_y: int
    header_height: int
    legend_width: int
    max_inflated_inches: float
    title_font: ImageFont.ImageFont
    subtitle_font: ImageFont.ImageFont
    label_font: ImageFont.ImageFont


def create_render_context(
    project: DesignProject,
    cell_px: int,
    margin: int,
    background: str,
    extra_height_px: int = 0,
    header_height: int = 82,
    legend_width: int = 250,
    label_gutter: int = 32,
) -> RenderContext:
    """Create a canvas plus palette and size lookups for a project."""

    max_x = max((unit.x for unit in project.layout.units), default=float(project.layout.columns - 1))
    max_y = max((unit.y for unit in project.layout.units), default=float(project.layout.rows - 1))
    artwork_width = int((max(max_x + 1, project.layout.columns)) * cell_px)
    artwork_height = int((max(max_y + 1, project.layout.rows)) * cell_px)
    width = artwork_width + margin * 2 + label_gutter + legend_width
    height = artwork_height + margin * 2 + header_height + extra_height_px
    image, draw = create_canvas(width, height, background)
    colors = {color.id: color for color in project.palette}
    sizes = {size.id: size for size in project.sizes}
    max_inflated = max((sizes[unit.size_id].inflated_inches for unit in project.layout.units), default=5.0)
    return RenderContext(
        image=image,
        draw=draw,
        colors=colors,
        sizes=sizes,
        cell_px=cell_px,
        margin=margin,
        origin_x=margin + label_gutter,
        origin_y=margin + header_height + extra_height_px,
        header_height=header_height,
        legend_width=legend_width,
        max_inflated_inches=max_inflated,
        title_font=_font(22),
        subtitle_font=_font(14),
        label_font=_font(12),
    )


def unit_center(unit: BalloonUnit, context: RenderContext, y_offset: float = 0.0, use_offset_coordinates: bool = True) -> tuple[float, float]:
    """Return the pixel center for a layout unit."""

    x_value = unit.x if use_offset_coordinates else float(unit.column)
    y_value = unit.y if use_offset_coordinates else float(unit.row)
    return (
        context.origin_x + x_value * context.cell_px + context.cell_px / 2,
        context.origin_y + y_value * context.cell_px + context.cell_px / 2 + y_offset,
    )


def unit_radius(unit: BalloonUnit, context: RenderContext, scale: float = 0.38, minimum: float = 10.0) -> float:
    """Scale rendered balloon radius by configured inflated size."""

    inflated = context.sizes[unit.size_id].inflated_inches
    metadata_scale = float(unit.metadata.get("render_radius_scale", 1.0))
    return max(minimum, (inflated / context.max_inflated_inches) * context.cell_px * scale * metadata_scale)


def draw_unit(
    unit: BalloonUnit,
    context: RenderContext,
    center: tuple[float, float],
    radius: float,
    label: str | None = None,
) -> None:
    """Draw a unit using its shape/type metadata."""

    fill = context.colors[unit.color_id].hex
    outline = "#555555" if readable_text_color(fill) == "#111111" else "#222222"
    if unit.shape in {ShapeType.LINK, ShapeType.OVAL} or unit.unit_type == UnitType.QLINK:
        draw_rotated_link(
            context.image,
            center,
            (int(radius * 2.0), int(radius * 0.9)),
            unit.rotation_degrees,
            fill,
            outline=outline,
        )
    else:
        draw_circle(context.draw, center, radius, fill, outline=outline)

    if label:
        bbox = context.draw.textbbox((0, 0), label, font=context.label_font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        context.draw.text(
            (center[0] - text_width / 2, center[1] - text_height / 2),
            label,
            fill=readable_text_color(fill),
            font=context.label_font,
        )


def draw_header(context: RenderContext, title: str, subtitle: str) -> None:
    """Draw a consistent image header."""

    x = context.margin
    y = 18
    context.draw.text((x, y), title, fill="#1F2933", font=context.title_font)
    context.draw.text((x, y + 30), subtitle, fill="#52616B", font=context.subtitle_font)
    context.draw.line(
        (context.margin, context.header_height - 4, context.image.width - context.margin, context.header_height - 4),
        fill="#D9E2EC",
        width=2,
    )


def draw_grid_labels(context: RenderContext, rows: int, columns: int, y_offset: float = 0.0) -> None:
    """Draw readable row and column labels around the artwork."""

    for column in range(columns):
        x = context.origin_x + column * context.cell_px + context.cell_px / 2 - 4
        context.draw.text((x, context.origin_y - 22 + y_offset), str(column + 1), fill="#52616B", font=context.label_font)
    for row in range(rows):
        y = context.origin_y + row * context.cell_px + context.cell_px / 2 - 6 + y_offset
        context.draw.text((context.origin_x - 28, y), str(row + 1), fill="#52616B", font=context.label_font)


def draw_legend(project: DesignProject, context: RenderContext, title: str = "Legend") -> None:
    """Draw a compact color/material legend on the right side."""

    x = context.image.width - context.legend_width + 18
    y = context.origin_y
    context.draw.rounded_rectangle(
        (x - 12, y - 18, context.image.width - context.margin, context.image.height - context.margin),
        radius=12,
        fill="#F7F9FB",
        outline="#D9E2EC",
        width=2,
    )
    context.draw.text((x, y - 8), title, fill="#1F2933", font=context.subtitle_font)
    y += 22

    for color in project.palette:
        count = project.counts.by_color.get(color.id, 0)
        visible_count = project.counts.visible_by_color.get(color.id, 0)
        if count == 0 and visible_count == 0:
            continue
        context.draw.ellipse((x, y, x + 16, y + 16), fill=color.hex, outline="#333333", width=2)
        context.draw.text(
            (x + 24, y - 1),
            f"{color.id} {color.name}: {count}",
            fill="#1F2933",
            font=context.label_font,
        )
        y += 20

    y += 8
    context.draw.text((x, y), "Sizes / Types", fill="#1F2933", font=context.subtitle_font)
    y += 22
    for size_id, count in project.counts.by_size.items():
        size_label = context.sizes[size_id].label
        context.draw.text((x, y), f"{size_id} {size_label}: {count}", fill="#1F2933", font=context.label_font)
        y += 18
    y += 6
    for unit_type, count in project.counts.by_type.items():
        context.draw.text((x, y), f"{unit_type}: {count}", fill="#1F2933", font=context.label_font)
        y += 18


def readable_text_color(hex_color: str) -> str:
    """Choose black or white text based on fill luminance."""

    red = int(hex_color[1:3], 16)
    green = int(hex_color[3:5], 16)
    blue = int(hex_color[5:7], 16)
    luminance = (0.299 * red) + (0.587 * green) + (0.114 * blue)
    return "#111111" if luminance > 150 else "#FFFFFF"


def _font(size: int) -> ImageFont.ImageFont:
    """Load a readable default font at a requested size."""

    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()
