from core.models import GenerationOptions
from techniques.duplet_square import DupletSquareTechnique


def test_duplet_square_multiplier_logic() -> None:
    technique = DupletSquareTechnique()
    layout = technique.generate_layout(GenerationOptions(subject="dinosaur"))
    counts = technique.calculate_counts(layout)

    assert counts.total_visible_units == 432
    assert counts.total_balloons == 864
    assert counts.by_type["duplet"] == 864
    assert counts.visible_by_color["C4"] == 177
    assert counts.by_color["C4"] == 354
    assert counts.by_color["C2"] == 508
