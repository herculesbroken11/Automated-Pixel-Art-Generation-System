"""Ribbon or column breakdown renderer."""

from __future__ import annotations

from pathlib import Path

from core.models import DesignProject
from rendering.unit_renderer import create_render_context, draw_grid_labels, draw_header, draw_legend, draw_unit, unit_center


def render_ribbon(project: DesignProject, output_path: Path, cell_px: int = 32, margin: int = 28) -> Path:
    """Render a column-oriented construction breakdown."""

    context = create_render_context(project, cell_px, margin, "#F7F9FB", extra_height_px=8)
    draw_header(
        context,
        "Ribbon / Column Breakdown",
        f"{project.design_name} | visible units: {project.counts.total_visible_units} | balloons: {project.counts.total_balloons}",
    )
    draw_grid_labels(context, project.layout.rows, project.layout.columns, y_offset=8)

    for unit in project.layout.units:
        center = unit_center(unit, context, y_offset=8, use_offset_coordinates=False)
        draw_unit(unit, context, center, cell_px * 0.28, label=unit.color_id)
    draw_legend(project, context, "Build Counts")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    context.image.save(output_path)
    return output_path
