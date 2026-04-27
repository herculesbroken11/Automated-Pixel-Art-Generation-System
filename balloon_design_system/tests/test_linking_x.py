from core.models import GenerationOptions
from techniques.linking_x import LinkingXTechnique


def test_linking_x_counts_plain_and_qlink_types() -> None:
    technique = LinkingXTechnique()
    layout = technique.generate_layout(GenerationOptions(subject="star"))
    counts = technique.calculate_counts(layout)

    assert counts.total_visible_units == 225
    assert counts.by_type["qlink"] == 40
    assert counts.by_type["plain"] == 185
    assert counts.by_size["S9"] == 26
    assert counts.by_size["S11"] == 14
    assert counts.by_size["S5"] == 185
    assert counts.by_color_type_size["C4|qlink|S9"] == 25
    assert counts.by_color_type_size["C2|plain|S5"] == 11
