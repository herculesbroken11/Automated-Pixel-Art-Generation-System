from core.models import GenerationOptions
from techniques.alternative_size import AlternativeSizeTechnique


def test_alternative_size_counts_large_and_small_units() -> None:
    technique = AlternativeSizeTechnique()
    layout = technique.generate_layout(GenerationOptions(subject="rocket"))
    counts = technique.calculate_counts(layout)

    assert counts.total_visible_units == 195
    assert counts.by_type["large"] == 91
    assert counts.by_type["small"] == 104
    assert counts.by_size["S12"] == 91
    assert counts.by_size["S9"] == 104
    assert counts.by_color_and_size["C1|S12"] == 33
    assert counts.by_color_and_size["C6|S9"] == 81
