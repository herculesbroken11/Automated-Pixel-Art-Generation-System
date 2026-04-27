"""Default balloon color definitions."""

from __future__ import annotations

from core.models import ColorDefinition


DEFAULT_COLORS: list[ColorDefinition] = [
    ColorDefinition(id="C1", name="Red", hex="#E53935", rgb=(229, 57, 53), balloon_color_name="Red"),
    ColorDefinition(id="C2", name="Blue", hex="#1E88E5", rgb=(30, 136, 229), balloon_color_name="Blue"),
    ColorDefinition(id="C3", name="Yellow", hex="#FDD835", rgb=(253, 216, 53), balloon_color_name="Yellow"),
    ColorDefinition(id="C4", name="Green", hex="#43A047", rgb=(67, 160, 71), balloon_color_name="Green"),
    ColorDefinition(id="C5", name="Black", hex="#212121", rgb=(33, 33, 33), balloon_color_name="Black"),
    ColorDefinition(id="C6", name="White", hex="#FAFAFA", rgb=(250, 250, 250), balloon_color_name="White"),
]


def get_default_palette() -> list[ColorDefinition]:
    """Return a copy of the default palette."""

    return [color.model_copy(deep=True) for color in DEFAULT_COLORS]


def color_map(colors: list[ColorDefinition]) -> dict[str, ColorDefinition]:
    """Index colors by id."""

    return {color.id: color for color in colors}
