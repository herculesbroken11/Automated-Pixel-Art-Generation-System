"""Image export orchestration."""

from __future__ import annotations

from pathlib import Path

from core.models import DesignProject
from rendering.color_code_renderer import render_color_code
from rendering.full_design_renderer import render_full_design
from rendering.ribbon_renderer import render_ribbon


def export_images(project: DesignProject, output_dir: Path) -> dict[str, Path]:
    """Render all Phase 1 PNG outputs."""

    output_dir.mkdir(parents=True, exist_ok=True)
    return {
        "preview_png": render_full_design(project, output_dir / "full_design.png"),
        "ribbon_png": render_ribbon(project, output_dir / "ribbon.png"),
        "color_code_png": render_color_code(project, output_dir / "color_code.png"),
    }
