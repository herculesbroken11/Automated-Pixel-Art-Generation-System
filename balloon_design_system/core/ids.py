"""Identifier helpers."""

from __future__ import annotations

import re
from uuid import uuid4


def slugify(value: str) -> str:
    """Convert arbitrary text into a stable filesystem-friendly slug."""

    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return cleaned or "design"


def new_design_id(prefix: str = "bd") -> str:
    """Create a short unique design identifier."""

    return f"{prefix}_{uuid4().hex[:12]}"


def unit_id(row: int, column: int, layer: int = 0) -> str:
    """Create a deterministic unit id for a layout coordinate."""

    return f"u_r{row:03d}_c{column:03d}_l{layer:02d}"
