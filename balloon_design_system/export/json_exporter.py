"""JSON export for design projects."""

from __future__ import annotations

from pathlib import Path

from core.models import DesignProject


def export_design_json(project: DesignProject, output_path: Path) -> Path:
    """Write a readable custom JSON design file."""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(project.model_dump_json(indent=2, by_alias=True), encoding="utf-8")
    return output_path
