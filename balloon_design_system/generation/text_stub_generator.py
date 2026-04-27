"""Local text stub generation orchestration."""

from __future__ import annotations

from core.colors import get_default_palette
from core.ids import new_design_id
from core.models import DesignProject, GenerationOptions, SourceInfo
from core.sizes import get_default_sizes
from core.validation import validate_project
from techniques.registry import TechniqueRegistry


def build_stub_project(registry: TechniqueRegistry, technique_id: str, options: GenerationOptions) -> DesignProject:
    """Build a complete project using a technique's Phase 2 demo layout."""

    technique = registry.get(technique_id)
    palette = get_default_palette()
    sizes = get_default_sizes()
    layout = technique.generate_layout(options)
    counts = technique.calculate_counts(layout)
    dimensions = technique.estimate_dimensions(layout, sizes, options)
    project = DesignProject(
        design_id=new_design_id(),
        design_name=f"{_display_subject(options.subject)} Balloon Recipe",
        source=SourceInfo(input_value=options.subject, variation_index=options.variation_index),
        technique=technique.definition(),
        layout=layout,
        palette=palette,
        sizes=sizes,
        counts=counts,
        physical_dimensions=dimensions,
    )
    validate_project(project)
    return project


def _display_subject(subject: str) -> str:
    """Convert CLI subject text into a readable title."""

    return subject.replace("_", " ").replace("-", " ").title()
