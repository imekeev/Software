"""User-facing output layer: structured result + escaped, consistent messages."""

from __future__ import annotations

import html
from typing import Any

# Same codes and wording as the Excel low-code implementation (column I).
ERROR_MESSAGES = {
    "INVALID_TITLE": "Title must be text",
    "EMPTY_TITLE": "Title cannot be empty",
    "TITLE_TOO_LONG": "Max 100 chars",
    "INVALID_PRIORITY": "Use low/medium/high",
    "INVALID_DUE_DAYS": "Must be integer",
    "DUE_DAYS_OUT_OF_RANGE": "Allowed 0..365",
    "DUPLICATE_TITLE": "Task already exists",
}


def sanitize_text(value: str) -> str:
    return html.escape(value, quote=True)


def format_output(ok: bool, code: str, task: dict[str, Any] | None) -> dict[str, Any]:
    if not ok or task is None:
        text = ERROR_MESSAGES.get(code, "Unable to process task request")
        return {"ok": False, "code": code, "message": f"{code}: {text}", "task": None}

    safe_title = sanitize_text(task["title"])
    safe_priority = sanitize_text(task["priority"])
    return {
        "ok": True,
        "code": "OK",
        "message": f"OK: Added '{safe_title}' [{safe_priority}, {task['due_days']}d]",
        "task": {**task, "title": safe_title, "priority": safe_priority},
    }
