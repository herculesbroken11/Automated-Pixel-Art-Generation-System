"""n8n integration placeholder for Phase 6."""

from __future__ import annotations


def build_n8n_response(design_id: str, output_paths: dict[str, str]) -> dict[str, object]:
    """Return a future n8n-compatible response body."""

    return {"design_id": design_id, "status": "generated", "outputs": output_paths}
