"""Technique-aware material counting."""

from __future__ import annotations

from collections import Counter

from core.models import CountSummary, DesignLayout


def calculate_counts(layout: DesignLayout) -> CountSummary:
    """Calculate visible and physical balloon counts for a layout."""

    visible_units = [unit for unit in layout.units if unit.visible]
    by_color: Counter[str] = Counter()
    visible_by_color: Counter[str] = Counter()
    by_size: Counter[str] = Counter()
    by_type: Counter[str] = Counter()
    by_color_and_size: Counter[str] = Counter()
    by_color_type_size: Counter[str] = Counter()

    for unit in visible_units:
        quantity = unit.balloon_quantity
        visible_by_color[unit.color_id] += 1
        by_color[unit.color_id] += quantity
        by_size[unit.size_id] += quantity
        by_type[str(unit.unit_type)] += quantity
        by_color_and_size[f"{unit.color_id}|{unit.size_id}"] += quantity
        by_color_type_size[f"{unit.color_id}|{unit.unit_type}|{unit.size_id}"] += quantity

    return CountSummary(
        total_visible_units=len(visible_units),
        total_balloons=sum(unit.balloon_quantity for unit in visible_units),
        by_color=dict(sorted(by_color.items())),
        visible_by_color=dict(sorted(visible_by_color.items())),
        by_size=dict(sorted(by_size.items())),
        by_type=dict(sorted(by_type.items())),
        by_color_and_size=dict(sorted(by_color_and_size.items())),
        by_color_type_size=dict(sorted(by_color_type_size.items())),
    )
