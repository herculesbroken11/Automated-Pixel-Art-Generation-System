"""Shared enum values for the recipe engine."""

from enum import StrEnum


class TechniqueId(StrEnum):
    """Supported construction techniques."""

    ALTERNATIVE_SIZE = "alternative_size"
    DUPLET_SQUARE = "duplet_square"
    LINKING_X = "linking_x"


class UnitType(StrEnum):
    """Physical or recipe unit type."""

    PLAIN = "plain"
    DUPLET = "duplet"
    QLINK = "qlink"
    LARGE = "large"
    SMALL = "small"


class ShapeType(StrEnum):
    """Renderable primitive shape."""

    CIRCLE = "circle"
    OVAL = "oval"
    LINK = "link"


class InputType(StrEnum):
    """Source input category."""

    TEXT = "text"
    IMAGE = "image"
    STUB = "stub"


class ScaleMode(StrEnum):
    """Physical scaling behavior."""

    FIXED_HEIGHT = "fixed_height"
    AUTO = "auto"
