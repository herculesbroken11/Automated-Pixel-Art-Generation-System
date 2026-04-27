"""Color-coded recipe renderer."""

from __future__ import annotations

from pathlib import Path

from core.models import DesignProject
from rendering.unit_renderer import create_render_context, draw_grid_labels, draw_header, draw_legend, draw_unit, unit_center


def render_color_code(project: DesignProject, output_path: Path, cell_px: int = 36, margin: int = 28) -> Path:
    """Render a recipe view emphasizing color ids."""

    context = create_render_context(project, cell_px, margin, "#FFFFFF")
    draw_header(context, "Color-Coded Recipe View", f"{project.design_name} | {project.technique.name}")
    draw_grid_labels(context, project.layout.rows, project.layout.columns)
    for unit in project.layout.units:
        draw_unit(unit, context, unit_center(unit, context), cell_px * 0.3, label=unit.color_id)
    draw_legend(project, context, "Color Key")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    context.image.save(output_path)
    return output_path
