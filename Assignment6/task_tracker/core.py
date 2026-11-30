"""Core business logic: duplicate detection and task creation (no I/O)."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

from task_tracker.validator import normalize_title


def _title_key(title: Any) -> str:
    return normalize_title(str(title)).casefold()


def add_task_logic(
    tasks: list[dict[str, Any]], normalized_input: dict[str, Any]
) -> tuple[bool, str, dict[str, Any] | None, list[dict[str, Any]]]:
    """Return (created, code, new_task, next_tasks). The input list is never mutated."""
    target_key = _title_key(normalized_input["title"])
    for existing in tasks:
        if _title_key(existing.get("title", "")) == target_key:
            return False, "DUPLICATE_TITLE", None, tasks

    updated_tasks = deepcopy(tasks)
    next_id = max((int(t.get("id", 0)) for t in updated_tasks), default=0) + 1
    new_task = {
        "id": next_id,
        "title": normalized_input["title"],
        "priority": normalized_input["priority"],
        "due_days": normalized_input["due_days"],
        "status": "open",
    }
    updated_tasks.append(new_task)
    return True, "OK", new_task, updated_tasks
