"""Linking X Pattern sample technique."""

from __future__ import annotations

from core.enums import TechniqueId
from core.ids import unit_id
from core.models import BalloonUnit, DesignLayout, GenerationOptions
from techniques.base import BalloonTechnique
from techniques.config import LINKING_PLAIN_UNIT, LINKING_QLINK_UNIT, LINKING_X_CONFIG, UnitBehavior
from techniques.patterns import COLOR_CODES, LINKING_X_TREE


class LinkingXTechnique(BalloonTechnique):
    """Combines q-link and plain balloon units in an X-style pattern."""

    technique_id = TechniqueId.LINKING_X
    display_name = "Linking X Pattern"
    description = "Uses rotated linking balloons and plain round balloons in one layout."
    spacing_multiplier = 1.15
    config = LINKING_X_CONFIG

    def generate_layout(self, options: GenerationOptions) -> DesignLayout:
        units: list[BalloonUnit] = []
        pattern = LINKING_X_TREE

        for row, pattern_row in enumerate(pattern):
            for column, symbol in enumerate(pattern_row):
                if symbol == ".":
                    continue

                behavior = self._unit_behavior(row, column, symbol)
                rotation = self._rotation(row, column) if behavior == LINKING_QLINK_UNIT else 0.0
                x_offset = 0.15 if behavior == LINKING_QLINK_UNIT and rotation < 0 else 0.0
                metadata = {
                    **(behavior.metadata or {}),
                    "sample_subject": options.subject,
                    "pattern_symbol": symbol,
                    "orientation": "diagonal" if behavior == LINKING_QLINK_UNIT else "anchor",
                    "render_radius_scale": behavior.render_radius_scale,
                }
                units.append(
                    BalloonUnit(
                        id=unit_id(row, column),
                        row=row,
                        column=column,
                        x=float(column) + x_offset,
                        y=float(row),
                        unit_type=behavior.unit_type,
                        shape=behavior.shape,
                        rotation_degrees=rotation,
                        color_id=COLOR_CODES[symbol],
                        size_id=self._size_id(row, column, behavior),
                        balloon_quantity=behavior.balloon_quantity,
                        metadata=metadata,
                    )
                )

        return DesignLayout(
            rows=self.config.rows,
            columns=self.config.columns,
            units=units,
            spacing_inches=self.config.spacing_inches,
            metadata={
                "pattern": self.config.pattern_name,
                "construction": "mixed qlink and plain round balloons in an X-style arrangement",
                "qlink_size_options": ["S9", "S11"],
                "plain_size_options": ["S5"],
            },
        )

    def _unit_behavior(self, row: int, column: int, symbol: str) -> UnitBehavior:
        """Use q-link balloons on diagonals and plain balloons as anchors/fill."""

        if symbol in {"W", "B"}:
            return LINKING_PLAIN_UNIT
        on_diagonal = row == column or row + column == self.config.columns - 1
        center_cross = row == self.config.rows // 2 or column == self.config.columns // 2
        return LINKING_QLINK_UNIT if on_diagonal or center_cross else LINKING_PLAIN_UNIT

    def _rotation(self, row: int, column: int) -> float:
        """Return q-link orientation in degrees."""

        if row == column:
            return 45.0
        if row + column == self.config.columns - 1:
            return -45.0
        return 90.0 if column == self.config.columns // 2 else 0.0

    def _size_id(self, row: int, column: int, behavior: UnitBehavior) -> str:
        """Vary q-link sizes while keeping plain anchors small."""

        if behavior != LINKING_QLINK_UNIT:
            return behavior.size_id
        return "S9" if (row + column) % 2 == 0 else behavior.size_id
