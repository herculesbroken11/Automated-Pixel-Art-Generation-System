from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from api.main import app


def test_health_endpoint() -> None:
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_generate_endpoint_creates_artifacts(tmp_path: Path) -> None:
    client = TestClient(app)

    response = client.post(
        "/generate",
        json={
            "subject": "rocket",
            "technique": "alternative_size",
            "variation_count": 1,
            "output_format": "all",
            "output_dir": str(tmp_path / "api_jobs"),
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "completed"
    assert payload["subject"] == "rocket"
    assert payload["technique"] == "alternative_size"
    assert payload["job_id"].startswith("job_")
    assert "\\" not in payload["output_folder"]

    files = payload["files"]
    assert set(files) == {"json", "pdf", "full_design_png", "ribbon_png", "color_code_png"}
    for file_path in files.values():
        assert "\\" not in file_path
        artifact = Path(file_path)
        assert artifact.exists()
        assert artifact.stat().st_size > 0


def test_generate_endpoint_invalid_technique_returns_400(tmp_path: Path) -> None:
    client = TestClient(app)

    response = client.post(
        "/generate",
        json={
            "subject": "rocket",
            "technique": "unknown",
            "output_dir": str(tmp_path / "api_jobs"),
        },
    )

    assert response.status_code == 400
    assert "Unsupported technique" in response.json()["detail"]


def test_generate_endpoint_invalid_output_format_returns_validation_error() -> None:
    client = TestClient(app)

    response = client.post(
        "/generate",
        json={
            "subject": "rocket",
            "technique": "alternative_size",
            "output_format": "docx",
        },
    )

    assert response.status_code == 422


def test_generate_endpoint_multiple_variations(tmp_path: Path) -> None:
    client = TestClient(app)

    response = client.post(
        "/generate",
        json={
            "subject": "tree",
            "technique": "linking_x",
            "variation_count": 2,
            "output_dir": str(tmp_path / "api_jobs"),
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["variations"] is not None
    assert len(payload["variations"]) == 2
    assert payload["variations"][0]["output_folder"].endswith("variation_1")
    assert payload["variations"][1]["output_folder"].endswith("variation_2")
