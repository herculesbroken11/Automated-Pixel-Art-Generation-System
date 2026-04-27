from core.counts import calculate_counts
from core.enums import ShapeType, UnitType
from core.ids import unit_id
from core.models import BalloonUnit, DesignLayout


def test_count_calculation_uses_balloon_quantity() -> None:
    layout = DesignLayout(
        rows=1,
        columns=2,
        units=[
            BalloonUnit(
                id=unit_id(0, 0),
                row=0,
                column=0,
                x=0,
                y=0,
                unit_type=UnitType.DUPLET,
                shape=ShapeType.CIRCLE,
                color_id="C1",
                size_id="S5",
                balloon_quantity=2,
            ),
            BalloonUnit(
                id=unit_id(0, 1),
                row=0,
                column=1,
                x=1,
                y=0,
                unit_type=UnitType.PLAIN,
                shape=ShapeType.CIRCLE,
                color_id="C1",
                size_id="S5",
                balloon_quantity=1,
            ),
        ],
    )

    counts = calculate_counts(layout)

    assert counts.total_visible_units == 2
    assert counts.total_balloons == 3
    assert counts.by_color["C1"] == 3
