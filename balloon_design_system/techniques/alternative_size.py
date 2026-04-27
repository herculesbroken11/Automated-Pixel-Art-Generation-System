"""Alternative Size Pack sample technique."""

from __future__ import annotations

from core.enums import TechniqueId
from core.ids import unit_id
from core.models import BalloonUnit, DesignLayout, GenerationOptions
from techniques.base import BalloonTechnique
from techniques.config import ALTERNATIVE_LARGE_UNIT, ALTERNATIVE_SIZE_CONFIG, ALTERNATIVE_SMALL_UNIT, UnitBehavior
from techniques.patterns import ALTERNATIVE_SIZE_ROCKET, COLOR_CODES


class AlternativeSizeTechnique(BalloonTechnique):
    """Alternates large and small balloon units in a repeatable wall pattern."""

    technique_id = TechniqueId.ALTERNATIVE_SIZE
    display_name = "Alternative Size Pack"
    description = "Alternates large and small balloon units with size-aware counts."
    spacing_multiplier = 1.0
    config = ALTERNATIVE_SIZE_CONFIG

    def generate_layout(self, options: GenerationOptions) -> DesignLayout:
        units: list[BalloonUnit] = []
        pattern = ALTERNATIVE_SIZE_ROCKET

        for row, pattern_row in enumerate(pattern):
            for column, symbol in enumerate(pattern_row):
                behavior = self._unit_behavior(row, column, symbol)
                metadata = {
                    **(behavior.metadata or {}),
                    "sample_subject": options.subject,
                    "pattern_symbol": symbol,
                    "render_radius_scale": behavior.render_radius_scale,
                }
                units.append(
                    BalloonUnit(
                        id=unit_id(row, column),
                        row=row,
                        column=column,
                        x=float(column),
                        y=float(row),
                        unit_type=behavior.unit_type,
                        shape=behavior.shape,
                        color_id=COLOR_CODES[symbol],
                        size_id=behavior.size_id,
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
                "construction": "mixed large/small units; not a uniform one-pixel-one-balloon grid",
                "large_size_id": ALTERNATIVE_LARGE_UNIT.size_id,
                "small_size_id": ALTERNATIVE_SMALL_UNIT.size_id,
            },
        )

    def _unit_behavior(self, row: int, column: int, symbol: str) -> UnitBehavior:
        """Select large/small behavior while keeping foreground units visually prominent."""

        foreground = symbol not in {".", "W"}
        if foreground and (row + column) % 3 != 0:
            return ALTERNATIVE_LARGE_UNIT
        if (row + column) % 4 == 0:
            return ALTERNATIVE_LARGE_UNIT
        return ALTERNATIVE_SMALL_UNIT
