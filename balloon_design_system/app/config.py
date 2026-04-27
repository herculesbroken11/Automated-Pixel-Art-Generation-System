"""Application configuration."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel


class AppConfig(BaseModel):
    """Runtime configuration for local generation."""

    output_root: Path = Path("outputs")
    image_scale: int = 80
    image_margin: int = 48
    log_level: str = "INFO"


DEFAULT_CONFIG = AppConfig()
