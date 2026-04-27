import pytest
from pydantic import ValidationError

from core.colors import get_default_palette
from core.enums import ShapeType, UnitType
from core.models import BalloonUnit, ColorDefinition, DesignLayout, SizeDefinition


def test_balloon_unit_model_accepts_required_fields() -> None:
    unit = BalloonUnit(
        id="u1",
        row=0,
        column=0,
        x=0,
        y=0,
        unit_type=UnitType.PLAIN,
        shape=ShapeType.CIRCLE,
        color_id="C1",
        size_id="S5",
    )

    assert unit.balloon_quantity == 1
    assert get_default_palette()[0].id == "C1"


def test_color_definition_rejects_invalid_rgb() -> None:
    with pytest.raises(ValidationError):
        ColorDefinition(id="C_BAD", name="Bad", hex="#FFFFFF", rgb=(256, 0, 0), balloon_color_name="Bad")


def test_size_definition_requires_positive_inches() -> None:
    with pytest.raises(ValidationError):
        SizeDefinition(id="S_BAD", label="Bad", nominal_inches=0, inflated_inches=1)


def test_layout_requires_at_least_one_unit() -> None:
    with pytest.raises(ValidationError):
        DesignLayout(rows=1, columns=1, units=[])
