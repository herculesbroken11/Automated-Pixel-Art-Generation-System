"""Full design preview renderer."""

from __future__ import annotations

from pathlib import Path

from core.models import DesignProject
from rendering.unit_renderer import create_render_context, draw_grid_labels, draw_header, draw_legend, draw_unit, unit_center, unit_radius


def render_full_design(project: DesignProject, output_path: Path, cell_px: int = 38, margin: int = 28) -> Path:
    """Render a full layout preview PNG."""

    context = create_render_context(project, cell_px, margin, "#FFFFFF")
    draw_header(
        context,
        project.design_name,
        f"{project.technique.name} | {project.physical_dimensions.width_feet} ft W x {project.physical_dimensions.height_feet} ft H",
    )
    draw_grid_labels(context, project.layout.rows, project.layout.columns)
    for unit in project.layout.units:
        draw_unit(unit, context, unit_center(unit, context), unit_radius(unit, context))
    draw_legend(project, context, "Material Legend")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    context.image.save(output_path)
    return output_path
