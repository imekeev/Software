"""Command-line entry point for the Task Tracker demo."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from task_tracker.service import add_task


def run_demo() -> int:
    """Run sample valid, duplicate, invalid, and boundary task additions."""
    tasks: list[dict[str, Any]] = []

    scenarios: list[tuple[str, Any, Any, Any]] = [
        ("1. Valid task (normalizes whitespace & priority)", "  Prepare   Sprint   Demo  ", "HIGH", 7),
        ("2. Duplicate task (case-insensitive)", "prepare sprint demo", "low", 3),
        ("3. Invalid task (out-of-range due_days=366)", "Submit report", "medium", 366),
        ("4. Invalid task (bool due_days=True rejected)", "Review PR", "low", True),
        ("5. Invalid task (empty title)", "   \t\n  ", "medium", 5),
        ("6. Boundary task (due_days=365)", "Annual Architecture Review", "Medium", 365),
    ]

    print("=== Task Tracker add_task Demo ===\n")
    for label, title, priority, due_days in scenarios:
        result, tasks = add_task(tasks, title, priority, due_days)
        status_tag = "PASS" if result["ok"] else "REJECTED"
        print(f"[{status_tag}] {label}")
        print(f"  input   : title={title!r}, priority={priority!r}, due_days={due_days!r}")
        print(f"  code    : {result['code']}")
        print(f"  message : {result['message']}")
        if result["task"] is not None:
            print(f"  task    : {json.dumps(result['task'])}")
        print()

    print(f"Total stored tasks: {len(tasks)}")
    for task in tasks:
        print(
            f"  - #{task['id']} [{task['status']}] {task['title']} "
            f"(priority={task['priority']}, due_days={task['due_days']})"
        )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Task Tracker add_task demo")
    parser.add_argument("--demo", action="store_true", help="run the sample scenarios")
    args = parser.parse_args(argv)
    if args.demo:
        return run_demo()
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
