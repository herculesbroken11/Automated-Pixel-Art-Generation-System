"""Local filesystem storage helpers."""

from __future__ import annotations

from pathlib import Path


def ensure_output_dir(output_dir: Path) -> Path:
    """Create and return an output directory."""

    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir
