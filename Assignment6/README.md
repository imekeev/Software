# Task Tracker — `add_task(title, priority, due_days)`

Assignment #06 (Software Engineering). Code-based implementation.

Requirements: Python 3.9+ (standard library only, no third-party packages).

```bash
python3 -m unittest discover -s tests -v      # 14 unit tests + common suite
python3 -m tests.test_common_suite            # prints the 11-case common test table
python3 main.py --demo                        # CLI demonstration
```

Layers: `validator.py` (input validation) -> `core.py` (duplicate check, task creation)
-> `formatter.py` (user-facing message, HTML escaping) ; `service.py` orchestrates.
