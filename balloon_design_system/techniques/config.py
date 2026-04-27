"""Configuration objects for construction technique behavior."""

from __future__ import annotations

from dataclasses import dataclass

from core.enums import ShapeType, UnitType


@dataclass(frozen=True)
class UnitBehavior:
    """Configurable behavior for a visible construction unit."""

    unit_type: UnitType
    shape: ShapeType
    size_id: str
    balloon_quantity: int
    render_radius_scale: float = 1.0
    metadata: dict[str, object] | None = None


@dataclass(frozen=True)
class TechniqueLayoutConfig:
    """Reusable layout-level technique settings."""

    rows: int
    columns: int
    spacing_inches: float
    pattern_name: str
    row_offset: float = 0.0


ALTERNATIVE_SIZE_CONFIG = TechniqueLayoutConfig(
    rows=15,
    columns=13,
    spacing_inches=8.0,
    pattern_name="rocket_mural_mixed_sizes",
)

ALTERNATIVE_SMALL_UNIT = UnitBehavior(
    unit_type=UnitType.SMALL,
    shape=ShapeType.CIRCLE,
    size_id="S9",
    balloon_quantity=1,
    render_radius_scale=0.82,
    metadata={"size_role": "small", "construction_note": "smaller alternating unit"},
)

ALTERNATIVE_LARGE_UNIT = UnitBehavior(
    unit_type=UnitType.LARGE,
    shape=ShapeType.CIRCLE,
    size_id="S12",
    balloon_quantity=1,
    render_radius_scale=1.08,
    metadata={"size_role": "large", "construction_note": "larger forward-facing unit"},
)

DUPLET_SQUARE_CONFIG = TechniqueLayoutConfig(
    rows=18,
    columns=24,
    spacing_inches=3.5,
    pattern_name="dense_offset_duplet_mural",
    row_offset=0.5,
)

DUPLET_UNIT = UnitBehavior(
    unit_type=UnitType.DUPLET,
    shape=ShapeType.CIRCLE,
    size_id="S5",
    balloon_quantity=2,
    metadata={"construction": "front_back_duplet", "visible_to_actual_multiplier": 2},
)

LINKING_X_CONFIG = TechniqueLayoutConfig(
    rows=15,
    columns=15,
    spacing_inches=8.0,
    pattern_name="mixed_qlink_plain_x_pattern",
)

LINKING_QLINK_UNIT = UnitBehavior(
    unit_type=UnitType.QLINK,
    shape=ShapeType.LINK,
    size_id="S11",
    balloon_quantity=1,
    render_radius_scale=1.1,
    metadata={"connection_points": ["head", "tail"], "construction": "rotated_link_balloon"},
)

LINKING_PLAIN_UNIT = UnitBehavior(
    unit_type=UnitType.PLAIN,
    shape=ShapeType.CIRCLE,
    size_id="S5",
    balloon_quantity=1,
    metadata={"construction": "plain_round_anchor"},
)
