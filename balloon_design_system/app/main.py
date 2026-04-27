"""Command-line entry point for local Phase 1 generation."""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

from app.config import DEFAULT_CONFIG
from core.enums import ScaleMode
from core.ids import slugify
from core.models import ExportResult, GenerationOptions
from export.pipeline import export_project_artifacts
from generation.text_stub_generator import build_stub_project
from techniques.registry import build_default_registry

LOGGER = logging.getLogger(__name__)


def generate_design(
    technique_id: str,
    subject: str,
    output_dir: Path,
    scale_mode: ScaleMode = ScaleMode.AUTO,
    target_height_feet: float | None = None,
) -> ExportResult:
    """Generate one complete Phase 1 design artifact set."""

    registry = build_default_registry()
    options = GenerationOptions(
        subject=subject,
        scale_mode=scale_mode,
        target_height_feet=target_height_feet,
    )
    project = build_stub_project(registry, technique_id, options)
    export_result = export_project_artifacts(project, output_dir)
    LOGGER.info("Generated %s in %s", project.design_id, output_dir)
    return export_result


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser."""

    parser = argparse.ArgumentParser(description="Generate balloon design recipe artifacts.")
    subparsers = parser.add_subparsers(dest="command")
    generate = subparsers.add_parser("generate", help="Generate a sample design.")
    generate.add_argument("--technique", default="duplet_square", help="Technique id to use.")
    generate.add_argument("--subject", default="dinosaur", help="Subject prompt for the stub generator.")
    generate.add_argument("--output", type=Path, help="Output directory.")
    generate.add_argument("--target-height-feet", type=float, default=None, help="Optional fixed target height.")
    return parser


def main() -> None:
    """Run the CLI."""

    logging.basicConfig(level=DEFAULT_CONFIG.log_level, format="%(levelname)s %(name)s: %(message)s")
    parser = build_parser()
    args = parser.parse_args()

    if args.command in {None, "generate"}:
        subject = getattr(args, "subject", "dinosaur")
        technique = getattr(args, "technique", "duplet_square")
        output = getattr(args, "output", None) or DEFAULT_CONFIG.output_root / f"{slugify(subject)}_test"
        target_height = getattr(args, "target_height_feet", None)
        scale_mode = ScaleMode.FIXED_HEIGHT if target_height else ScaleMode.AUTO
        result = generate_design(technique, subject, Path(output), scale_mode, target_height)
        print(f"Generated files in {Path(output).resolve()}")
        print(f"- {result.json_file}")
        print(f"- {result.preview_png}")
        print(f"- {result.ribbon_png}")
        print(f"- {result.color_code_png}")
        print(f"- {result.pdf}")
        return

    parser.error(f"Unsupported command: {args.command}")


if __name__ == "__main__":
    main()
