"""Default balloon size configuration."""

from __future__ import annotations

from core.models import SizeDefinition


DEFAULT_SIZES: list[SizeDefinition] = [
    SizeDefinition(id="S3", label="3 inch", nominal_inches=3.0, inflated_inches=2.5),
    SizeDefinition(id="S35", label="3.5 inch", nominal_inches=3.5, inflated_inches=3.0),
    SizeDefinition(id="S4", label="4 inch", nominal_inches=4.0, inflated_inches=3.4),
    SizeDefinition(id="S45", label="4.5 inch", nominal_inches=4.5, inflated_inches=3.8),
    SizeDefinition(id="S5", label="5 inch", nominal_inches=5.0, inflated_inches=3.5),
    SizeDefinition(id="S75", label="7.5 inch", nominal_inches=7.5, inflated_inches=6.4),
    SizeDefinition(id="S9", label="9 inch", nominal_inches=9.0, inflated_inches=7.0),
    SizeDefinition(id="S11", label="11 inch", nominal_inches=11.0, inflated_inches=9.5),
    SizeDefinition(id="S12", label="12 inch", nominal_inches=12.0, inflated_inches=8.0),
]


def get_default_sizes() -> list[SizeDefinition]:
    """Return a copy of the configured sizes."""

    return [size.model_copy(deep=True) for size in DEFAULT_SIZES]


def size_map(sizes: list[SizeDefinition]) -> dict[str, SizeDefinition]:
    """Index sizes by id."""

    return {size.id: size for size in sizes}
