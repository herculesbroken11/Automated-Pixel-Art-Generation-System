"""Batch workflow placeholder for Phase 5."""

from __future__ import annotations

from workflows.job_models import GenerationJob


def run_batch_stub(jobs: list[GenerationJob]) -> int:
    """Return the number of jobs that would be processed in a later phase."""

    return len(jobs)
