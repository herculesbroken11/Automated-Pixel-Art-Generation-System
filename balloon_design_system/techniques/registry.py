"""Technique registry for dynamic strategy selection."""

from __future__ import annotations

from core.enums import TechniqueId
from techniques.base import BalloonTechnique


class TechniqueRegistry:
    """Stores available balloon technique implementations."""

    def __init__(self) -> None:
        self._techniques: dict[str, BalloonTechnique] = {}

    def register(self, technique: BalloonTechnique) -> None:
        """Register a technique instance."""

        self._techniques[str(technique.technique_id)] = technique

    def get(self, technique_id: str | TechniqueId) -> BalloonTechnique:
        """Return a technique by id."""

        key = str(technique_id)
        try:
            return self._techniques[key]
        except KeyError as exc:
            supported = ", ".join(sorted(self._techniques))
            raise ValueError(f"Unsupported technique '{key}'. Supported: {supported}") from exc

    def list_ids(self) -> list[str]:
        """List registered technique ids."""

        return sorted(self._techniques)


def build_default_registry() -> TechniqueRegistry:
    """Create a registry with all Phase 1 techniques."""

    from techniques.alternative_size import AlternativeSizeTechnique
    from techniques.duplet_square import DupletSquareTechnique
    from techniques.linking_x import LinkingXTechnique

    registry = TechniqueRegistry()
    registry.register(AlternativeSizeTechnique())
    registry.register(DupletSquareTechnique())
    registry.register(LinkingXTechnique())
    return registry
