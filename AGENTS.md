# AGENTS.md — Expense Tracker Audit

## Purpose & Architecture
Small standalone Python module for tracking expenses in memory and computing totals overall or by category.
- `tracker.py`: core domain functions (`add_expense`, `total_by_category`).
- `test_tracker.py`: unit tests built with Python's standard `unittest` module.

## Environment Setup
- Python 3.x standard library is sufficient for running baseline code and tests (`python3 --version`).
- No external services or secret environment variables are required.

## Safe Commands
- Compile check: `python3 -m py_compile tracker.py test_tracker.py`
- Unit tests: `python3 -m unittest -v`
- Inspect repository state: `git status`

## Coding Conventions & Test Expectations
- Keep functions small, typed (`list[dict]`, `float`, `str`), and side-effect free where possible (return new lists rather than mutating inputs in place).
- Any change to `tracker.py` must keep existing acceptance criteria passing and include corresponding unit tests in `test_tracker.py`.
- Keep changes minimal and scoped to the requested task.

## Forbidden Actions
- Never add, commit, or expose secrets, API keys, credentials, or real personal data.
- Never perform production deployments or external side-effecting releases.
- Never run destructive commands (such as `rm -rf` outside verified temporary paths, `git reset --hard`, or force-pushing).
- Never add or upgrade external dependencies without explicit human review and approval.