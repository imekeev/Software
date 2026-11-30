"""Input validation layer: type checks, normalisation and range rules."""

from __future__ import annotations

from typing import Any

VALID_PRIORITIES = {"low", "medium", "high"}
MAX_TITLE_LEN = 100
MIN_DUE_DAYS = 0
MAX_DUE_DAYS = 365


def normalize_title(title: str) -> str:
    """Trim and collapse internal whitespace (same rule as Excel TRIM)."""
    return " ".join(title.split())


def validate_task_input(
    title: Any, priority: Any, due_days: Any
) -> tuple[bool, str, dict[str, Any] | None]:
    """Return (is_valid, code, normalized_input). Never raises on bad input."""
    if not isinstance(title, str):
        return False, "INVALID_TITLE", None
    cleaned_title = normalize_title(title)
    if not cleaned_title:
        return False, "EMPTY_TITLE", None
    if len(cleaned_title) > MAX_TITLE_LEN:
        return False, "TITLE_TOO_LONG", None

    if not isinstance(priority, str):
        return False, "INVALID_PRIORITY", None
    normalized_priority = priority.strip().lower()
    if normalized_priority not in VALID_PRIORITIES:
        return False, "INVALID_PRIORITY", None

    # bool is a subclass of int in Python, so it must be rejected explicitly.
    if isinstance(due_days, bool) or not isinstance(due_days, int):
        return False, "INVALID_DUE_DAYS", None
    if due_days < MIN_DUE_DAYS or due_days > MAX_DUE_DAYS:
        return False, "DUE_DAYS_OUT_OF_RANGE", None

    return True, "OK", {
        "title": cleaned_title,
        "priority": normalized_priority,
        "due_days": due_days,
    }
