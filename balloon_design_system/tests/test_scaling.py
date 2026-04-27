from core.enums import ScaleMode
from core.models import GenerationOptions
from core.sizes import get_default_sizes
from techniques.duplet_square import DupletSquareTechnique


def test_fixed_height_scaling_sets_target_height() -> None:
    technique = DupletSquareTechnique()
    options = GenerationOptions(subject="dinosaur", scale_mode=ScaleMode.FIXED_HEIGHT, target_height_feet=5)
    layout = technique.generate_layout(options)

    dimensions = technique.estimate_dimensions(layout, get_default_sizes(), options)

    assert dimensions.height_feet == 5
    assert dimensions.width_feet > 0
