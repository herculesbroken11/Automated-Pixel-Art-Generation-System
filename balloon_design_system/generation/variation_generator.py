"""Placeholder variation generation utilities."""

from __future__ import annotations


def variation_subject(base_subject: str, variation_index: int) -> str:
    """Return a stable Phase 1 variation label."""

    return base_subject if variation_index == 1 else f"{base_subject} variation {variation_index}"
