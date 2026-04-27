"""Physical size estimation helpers."""

from __future__ import annotations

from core.enums import ScaleMode
from core.models import DesignLayout, GenerationOptions, PhysicalDimensions, SizeDefinition


def estimate_dimensions(
    layout: DesignLayout,
    sizes: list[SizeDefinition],
    options: GenerationOptions,
    spacing_multiplier: float = 1.0,
) -> PhysicalDimensions:
    """Estimate physical dimensions from layout size and balloon inflated size."""

    size_lookup = {size.id: size for size in sizes}
    used_sizes = [size_lookup[unit.size_id] for unit in layout.units if unit.visible and unit.size_id in size_lookup]
    max_inflated = max((size.inflated_inches for size in used_sizes), default=4.0)
    unit_spacing = layout.spacing_inches or max_inflated * spacing_multiplier

    max_x = max((unit.x for unit in layout.units if unit.visible), default=float(layout.columns - 1))
    max_y = max((unit.y for unit in layout.units if unit.visible), default=float(layout.rows - 1))
    natural_height = max(max_y + 1, layout.rows, 1) * unit_spacing
    natural_width = max(max_x + 1, layout.columns, 1) * unit_spacing

    if options.scale_mode == ScaleMode.FIXED_HEIGHT and options.target_height_feet:
        target_height_inches = options.target_height_feet * 12.0
        scale = target_height_inches / natural_height
        height_inches = target_height_inches
        width_inches = natural_width * scale
    else:
        height_inches = natural_height
        width_inches = natural_width
        if options.max_width_feet and width_inches > options.max_width_feet * 12.0:
            scale = (options.max_width_feet * 12.0) / width_inches
            height_inches *= scale
            width_inches *= scale

    return PhysicalDimensions(
        height_inches=round(height_inches, 2),
        width_inches=round(width_inches, 2),
        height_feet=round(height_inches / 12.0, 2),
        width_feet=round(width_inches / 12.0, 2),
        scale_mode=options.scale_mode,
        target_height_feet=options.target_height_feet,
        unit_spacing_inches=round(unit_spacing, 2),
    )
