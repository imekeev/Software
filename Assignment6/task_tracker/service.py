"""Orchestration: validator -> core logic -> formatter."""

from __future__ import annotations

from typing import Any

from task_tracker.core import add_task_logic
from task_tracker.formatter import format_output
from task_tracker.validator import validate_task_input


def add_task(
    tasks: list[dict[str, Any]], title: Any, priority: Any, due_days: Any
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Validate and add a task. Returns (result, tasks_after). Never raises on bad input."""
    valid, code, normalized = validate_task_input(title, priority, due_days)
    if not valid or normalized is None:
        return format_output(False, code, None), tasks

    created, logic_code, new_task, next_tasks = add_task_logic(tasks, normalized)
    if not created:
        return format_output(False, logic_code, None), tasks

    return format_output(True, logic_code, new_task), next_tasks
