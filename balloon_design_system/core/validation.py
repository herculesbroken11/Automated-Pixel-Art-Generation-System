"""Lightweight validation helpers beyond Pydantic field validation."""

from __future__ import annotations

from core.models import DesignProject


def validate_project(project: DesignProject) -> None:
    """Raise ValueError when a project has inconsistent references."""

    color_ids = {color.id for color in project.palette}
    size_ids = {size.id for size in project.sizes}
    for unit in project.layout.units:
        if unit.color_id not in color_ids:
            raise ValueError(f"Unknown color_id on unit {unit.id}: {unit.color_id}")
        if unit.size_id not in size_ids:
            raise ValueError(f"Unknown size_id on unit {unit.id}: {unit.size_id}")
