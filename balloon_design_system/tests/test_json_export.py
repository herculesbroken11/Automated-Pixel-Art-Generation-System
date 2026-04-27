import json
from pathlib import Path

from core.models import GenerationOptions
from export.json_exporter import export_design_json
from generation.text_stub_generator import build_stub_project
from techniques.registry import build_default_registry


def test_json_export_validity(tmp_path: Path) -> None:
    project = build_stub_project(
        build_default_registry(),
        "duplet_square",
        GenerationOptions(subject="dinosaur"),
    )
    output_path = export_design_json(project, tmp_path / "design.json")

    payload = json.loads(output_path.read_text(encoding="utf-8"))

    assert payload["schema_version"] == "1.0"
    assert payload["technique"]["id"] == "duplet_square"
    assert payload["counts"]["total_visible_units"] == 432
    assert payload["counts"]["total_balloons"] == 864
    assert payload["counts"]["by_color_type_size"]["C4|duplet|S5"] == 354
