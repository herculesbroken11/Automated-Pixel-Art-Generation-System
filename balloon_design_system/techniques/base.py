"""Base interface for balloon construction techniques."""

from __future__ import annotations

from abc import ABC, abstractmethod

from core.counts import calculate_counts
from core.enums import TechniqueId
from core.models import (
    CountSummary,
    DesignLayout,
    GenerationOptions,
    PhysicalDimensions,
    SizeDefinition,
    TechniqueDefinition,
)
from core.scaling import estimate_dimensions


class BalloonTechnique(ABC):
    """Common interface for all technique strategy modules."""

    technique_id: TechniqueId
    display_name: str
    description: str
    spacing_multiplier: float = 1.0

    @abstractmethod
    def generate_layout(self, options: GenerationOptions) -> DesignLayout:
        """Generate a Phase 1 layout for the technique."""

    def calculate_counts(self, layout: DesignLayout) -> CountSummary:
        """Calculate technique-aware counts from layout unit quantities."""

        return calculate_counts(layout)

    def estimate_dimensions(
        self,
        layout: DesignLayout,
        sizes: list[SizeDefinition],
        options: GenerationOptions,
    ) -> PhysicalDimensions:
        """Estimate real-world dimensions for the layout."""

        return estimate_dimensions(layout, sizes, options, self.spacing_multiplier)

    def definition(self) -> TechniqueDefinition:
        """Return public technique metadata."""

        return TechniqueDefinition(
            id=self.technique_id,
            name=self.display_name,
            description=self.description,
        )

    def render_metadata(self) -> dict[str, str]:
        """Return renderer hints."""

        return {"technique_id": str(self.technique_id), "display_name": self.display_name}
