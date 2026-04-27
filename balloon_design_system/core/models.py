"""Central Pydantic domain models for balloon recipes."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_serializer, field_validator

from core.enums import InputType, ScaleMode, ShapeType, TechniqueId, UnitType


class SourceInfo(BaseModel):
    """Information about the input that produced a design."""

    input_type: InputType = InputType.STUB
    input_value: str
    variation_index: int = 1


class ColorDefinition(BaseModel):
    """A reusable balloon color definition."""

    id: str
    name: str
    hex: str = Field(pattern=r"^#[0-9A-Fa-f]{6}$")
    rgb: tuple[int, int, int]
    balloon_color_name: str

    @field_validator("rgb")
    @classmethod
    def validate_rgb(cls, value: tuple[int, int, int]) -> tuple[int, int, int]:
        """Ensure RGB channels are valid 8-bit values."""

        if any(channel < 0 or channel > 255 for channel in value):
            raise ValueError("RGB channels must be between 0 and 255")
        return value


class SizeDefinition(BaseModel):
    """A configured balloon size."""

    id: str
    label: str
    nominal_inches: float = Field(gt=0)
    inflated_inches: float = Field(gt=0)


class TechniqueDefinition(BaseModel):
    """Public metadata for a construction technique."""

    id: TechniqueId
    name: str
    description: str


class BalloonUnit(BaseModel):
    """A single visible recipe unit with technique-aware physical quantity."""

    id: str
    row: int = Field(ge=0)
    column: int = Field(ge=0)
    x: float
    y: float
    layer: int = Field(default=0, ge=0)
    unit_type: UnitType
    shape: ShapeType
    rotation_degrees: float = 0.0
    color_id: str
    size_id: str
    visible: bool = True
    balloon_quantity: int = Field(default=1, ge=0)
    metadata: dict[str, Any] = Field(default_factory=dict)


class DesignLayout(BaseModel):
    """Technique layout containing all generated units."""

    rows: int = Field(gt=0)
    columns: int = Field(gt=0)
    units: list[BalloonUnit]
    spacing_inches: float | None = Field(default=None, gt=0)
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("units")
    @classmethod
    def require_units(cls, value: list[BalloonUnit]) -> list[BalloonUnit]:
        """Avoid exporting empty recipe layouts."""

        if not value:
            raise ValueError("DesignLayout must contain at least one unit")
        return value


class CountSummary(BaseModel):
    """Aggregated material counts for a generated design."""

    total_visible_units: int
    total_balloons: int
    by_color: dict[str, int] = Field(default_factory=dict)
    visible_by_color: dict[str, int] = Field(default_factory=dict)
    by_size: dict[str, int] = Field(default_factory=dict)
    by_type: dict[str, int] = Field(default_factory=dict)
    by_color_and_size: dict[str, int] = Field(default_factory=dict)
    by_color_type_size: dict[str, int] = Field(default_factory=dict)


class PhysicalDimensions(BaseModel):
    """Estimated real-world design dimensions."""

    height_inches: float
    width_inches: float
    height_feet: float
    width_feet: float
    scale_mode: ScaleMode
    target_height_feet: float | None = None
    unit_spacing_inches: float


class ExportResult(BaseModel):
    """Paths for generated artifacts."""

    model_config = ConfigDict(populate_by_name=True)

    preview_png: Path
    ribbon_png: Path
    color_code_png: Path
    pdf: Path
    json_file: Path = Field(alias="json")

    @field_serializer("preview_png", "ribbon_png", "color_code_png", "pdf", "json_file")
    def serialize_path(self, value: Path) -> str:
        """Serialize output paths as forward-slash strings for API/cloud compatibility."""

        return value.as_posix()


class GenerationOptions(BaseModel):
    """Options used by a technique when producing a layout."""

    subject: str
    scale_mode: ScaleMode = ScaleMode.AUTO
    target_height_feet: float | None = None
    max_width_feet: float | None = None
    variation_index: int = 1


class DesignProject(BaseModel):
    """Complete recipe project ready for rendering and export."""

    schema_version: str = "1.0"
    design_id: str
    design_name: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    source: SourceInfo
    technique: TechniqueDefinition
    layout: DesignLayout
    palette: list[ColorDefinition]
    sizes: list[SizeDefinition]
    counts: CountSummary
    physical_dimensions: PhysicalDimensions
    outputs: ExportResult | None = None
