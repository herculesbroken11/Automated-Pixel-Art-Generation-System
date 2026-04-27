"""API request and response models."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class OutputFormat(StrEnum):
    """Accepted output format selectors.

    Phase 2.5 still generates the full artifact set; this enum reserves the
    public contract for later selective exports.
    """

    ALL = "all"
    PDF = "pdf"
    JSON = "json"
    PNG = "png"


class GenerateRequest(BaseModel):
    """Request body for synchronous local generation."""

    subject: str = Field(min_length=1)
    technique: str = Field(min_length=1)
    target_height_feet: float | None = Field(default=None, gt=0)
    balloon_size: str | None = None
    variation_count: int = Field(default=1, ge=1, le=25)
    output_format: OutputFormat = OutputFormat.ALL
    output_dir: str = "outputs/api_jobs"


class GeneratedFiles(BaseModel):
    """Generated artifact paths returned by the API."""

    model_config = ConfigDict(populate_by_name=True)

    json_file: str = Field(alias="json")
    pdf: str
    full_design_png: str
    ribbon_png: str
    color_code_png: str


class VariationResult(BaseModel):
    """Artifact result for one variation."""

    variation_index: int
    output_folder: str
    files: GeneratedFiles


class GenerateResponse(BaseModel):
    """Response body for a completed generation request."""

    job_id: str
    status: str
    subject: str
    technique: str
    output_folder: str
    files: GeneratedFiles
    variations: list[VariationResult] | None = None
