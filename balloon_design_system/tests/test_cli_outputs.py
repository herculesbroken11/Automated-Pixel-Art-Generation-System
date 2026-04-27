from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def test_cli_generates_expected_artifacts(tmp_path: Path) -> None:
    output_dir = tmp_path / "rocket_alt"

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "app.main",
            "generate",
            "--technique",
            "alternative_size",
            "--subject",
            "rocket",
            "--output",
            str(output_dir),
        ],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    for file_name in ["design.json", "full_design.png", "ribbon.png", "color_code.png", "recipe.pdf"]:
        artifact = output_dir / file_name
        assert artifact.exists()
        assert artifact.stat().st_size > 0

    payload = json.loads((output_dir / "design.json").read_text(encoding="utf-8"))
    assert "\\" not in payload["outputs"]["preview_png"]
    assert payload["outputs"]["preview_png"].endswith("full_design.png")
