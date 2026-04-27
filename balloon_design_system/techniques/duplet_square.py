"""Duplet Square Pack sample technique."""

from __future__ import annotations

from core.enums import TechniqueId
from core.ids import unit_id
from core.models import BalloonUnit, DesignLayout, GenerationOptions
from techniques.base import BalloonTechnique
from techniques.config import DUPLET_SQUARE_CONFIG, DUPLET_UNIT
from techniques.patterns import COLOR_CODES, DUPLET_DINOSAUR


class DupletSquareTechnique(BalloonTechnique):
    """Represents visible wall dots as physical duplets."""

    technique_id = TechniqueId.DUPLET_SQUARE
    display_name = "Duplet Square Pack"
    description = "Uses duplet units where each visible cell usually counts as two balloons."
    spacing_multiplier = 0.9
    config = DUPLET_SQUARE_CONFIG

    def generate_layout(self, options: GenerationOptions) -> DesignLayout:
        units: list[BalloonUnit] = []
        pattern = DUPLET_DINOSAUR

        for row, pattern_row in enumerate(pattern):
            for column, symbol in enumerate(pattern_row):
                offset_row = row % 2 == 1
                metadata = {
                    **(DUPLET_UNIT.metadata or {}),
                    "sample_subject": options.subject,
                    "pattern_symbol": symbol,
                    "offset_row": offset_row,
                    "visible_units_represented": 1,
                }
                units.append(
                    BalloonUnit(
                        id=unit_id(row, column),
                        row=row,
                        column=column,
                        x=float(column) + (self.config.row_offset if offset_row else 0.0),
                        y=float(row),
                        unit_type=DUPLET_UNIT.unit_type,
                        shape=DUPLET_UNIT.shape,
                        color_id=COLOR_CODES[symbol],
                        size_id=DUPLET_UNIT.size_id,
                        balloon_quantity=DUPLET_UNIT.balloon_quantity,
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
                "construction": "dense offset duplet grid with front/back balloon multiplier",
                "default_multiplier": DUPLET_UNIT.balloon_quantity,
                "row_offset": self.config.row_offset,
            },
        )
