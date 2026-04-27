"""Export pipeline orchestration for generated design artifacts."""

from __future__ import annotations

import logging
from pathlib import Path

from core.models import DesignProject, ExportResult
from export.image_exporter import export_images
from export.json_exporter import export_design_json
from export.pdf_exporter import export_recipe_pdf
from storage.local_storage import ensure_output_dir

LOGGER = logging.getLogger(__name__)


def export_project_artifacts(project: DesignProject, output_dir: Path) -> ExportResult:
    """Export all Phase 1 artifacts and attach output paths to the project."""

    ensure_output_dir(output_dir)
    image_paths = export_images(project, output_dir)
    pdf_path = export_recipe_pdf(project, image_paths, output_dir / "recipe.pdf")
    result = ExportResult(
        preview_png=image_paths["preview_png"],
        ribbon_png=image_paths["ribbon_png"],
        color_code_png=image_paths["color_code_png"],
        pdf=pdf_path,
        json_file=output_dir / "design.json",
    )
    project.outputs = result
    export_design_json(project, result.json_file)
    LOGGER.info("Exported design artifacts to %s", output_dir)
    return result
