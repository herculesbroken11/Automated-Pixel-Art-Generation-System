"""Workflow job models for future batch/API integrations."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel


class GenerationJob(BaseModel):
    """Minimal local generation job."""

    technique: str
    subject: str
    output_dir: Path
    variation_index: int = 1
