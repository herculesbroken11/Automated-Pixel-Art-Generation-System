"""API service layer that delegates to the existing recipe engine."""

from __future__ import annotations

from pathlib import Path

from core.enums import ScaleMode
from core.ids import new_design_id
from core.models import ExportResult, GenerationOptions
from export.pipeline import export_project_artifacts
from generation.text_stub_generator import build_stub_project
from techniques.registry import TechniqueRegistry, build_default_registry

from api.models import GeneratedFiles, GenerateRequest, GenerateResponse, VariationResult


class GenerationService:
    """Thin orchestration service for API-driven generation."""

    def __init__(self, registry: TechniqueRegistry | None = None) -> None:
        self.registry = registry or build_default_registry()

    def generate(self, request: GenerateRequest) -> GenerateResponse:
        """Generate one job synchronously and return normalized artifact paths."""

        if request.technique not in self.registry.list_ids():
            supported = ", ".join(self.registry.list_ids())
            raise ValueError(f"Unsupported technique '{request.technique}'. Supported: {supported}")

        job_id = new_design_id("job")
        job_folder = Path(request.output_dir) / job_id
        variations: list[VariationResult] = []

        for variation_index in range(1, request.variation_count + 1):
            output_folder = job_folder if request.variation_count == 1 else job_folder / f"variation_{variation_index}"
            export_result = self._generate_variation(request, output_folder, variation_index)
            variations.append(
                VariationResult(
                    variation_index=variation_index,
                    output_folder=output_folder.as_posix(),
                    files=_files_from_export_result(export_result),
                )
            )

        first = variations[0]
        return GenerateResponse(
            job_id=job_id,
            status="completed",
            subject=request.subject,
            technique=request.technique,
            output_folder=job_folder.as_posix(),
            files=first.files,
            variations=variations if request.variation_count > 1 else None,
        )

    def _generate_variation(self, request: GenerateRequest, output_folder: Path, variation_index: int) -> ExportResult:
        """Build and export one deterministic variation."""

        scale_mode = ScaleMode.FIXED_HEIGHT if request.target_height_feet else ScaleMode.AUTO
        options = GenerationOptions(
            subject=request.subject,
            scale_mode=scale_mode,
            target_height_feet=request.target_height_feet,
            variation_index=variation_index,
        )
        project = build_stub_project(self.registry, request.technique, options)
        if request.balloon_size:
            project.layout.metadata["requested_balloon_size"] = request.balloon_size
        project.layout.metadata["requested_output_format"] = str(request.output_format)
        return export_project_artifacts(project, output_folder)


def _files_from_export_result(export_result: ExportResult) -> GeneratedFiles:
    """Convert engine export paths into API response paths."""

    return GeneratedFiles(
        json_file=export_result.json_file.as_posix(),
        pdf=export_result.pdf.as_posix(),
        full_design_png=export_result.preview_png.as_posix(),
        ribbon_png=export_result.ribbon_png.as_posix(),
        color_code_png=export_result.color_code_png.as_posix(),
    )
