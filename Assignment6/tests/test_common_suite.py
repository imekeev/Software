"""Common test suite: the SAME 11 inputs as the Excel Test_Runner sheet (TC-01..TC-11).

Each case runs against the same initial store as the Excel 'Tasks' sheet.
Expected status and message are copied from the Excel expected columns.
"""

import unittest

from task_tracker.service import add_task

INITIAL_TASKS = [
    {"id": 1, "title": "Lab 6", "priority": "high", "due_days": 1, "status": "open"},
    {"id": 2, "title": "Prepare Sprint Demo", "priority": "high", "due_days": 7, "status": "open"},
    {"id": 3, "title": "Annual Architecture Review", "priority": "medium", "due_days": 365, "status": "open"},
]

CASES = [
    ("TC-01", " Read   research paper", "HIGH", 5, "PASS", "OK: Added 'Read research paper' [high, 5d]"),
    ("TC-02", "", "medium", 3, "REJECTED", "EMPTY_TITLE: Title cannot be empty"),
    ("TC-03", "Fix login bug", "urgent", 2, "REJECTED", "INVALID_PRIORITY: Use low/medium/high"),
    ("TC-04", "Deploy release", "low", -1, "REJECTED", "DUE_DAYS_OUT_OF_RANGE: Allowed 0..365"),
    ("TC-05", "Annual audit", "medium", 366, "REJECTED", "DUE_DAYS_OUT_OF_RANGE: Allowed 0..365"),
    ("TC-06", "Boundary task", "low", 365, "PASS", "OK: Added 'Boundary task' [low, 365d]"),
    ("TC-07", "lab 6", "low", 4, "REJECTED", "DUPLICATE_TITLE: Task already exists"),
    ("TC-08", "Write unit tests", "medium", "seven", "REJECTED", "INVALID_DUE_DAYS: Must be integer"),
    ("TC-09", "Boolean check", "high", True, "REJECTED", "INVALID_DUE_DAYS: Must be integer"),
    ("TC-10", "A" * 101, "low", 10, "REJECTED", "TITLE_TOO_LONG: Max 100 chars"),
    ("TC-11", "  prepare  sprint  demo ", "medium", 2, "REJECTED", "DUPLICATE_TITLE: Task already exists"),
]


class TestCommonSuite(unittest.TestCase):
    def test_common_cases(self):
        for case_id, title, priority, due_days, expected, message in CASES:
            with self.subTest(case=case_id):
                result, after = add_task(INITIAL_TASKS, title, priority, due_days)
                status = "PASS" if result["ok"] else "REJECTED"
                self.assertEqual(status, expected)
                self.assertEqual(result["message"], message)
                self.assertEqual(len(after), 4 if expected == "PASS" else 3)


def print_table() -> None:
    print(f"{'ID':6} {'Expected':9} {'Actual':9} {'Result':6} Message")
    for case_id, title, priority, due_days, expected, message in CASES:
        result, _ = add_task(INITIAL_TASKS, title, priority, due_days)
        status = "PASS" if result["ok"] else "REJECTED"
        verdict = "Pass" if (status == expected and result["message"] == message) else "Fail"
        print(f"{case_id:6} {expected:9} {status:9} {verdict:6} {result['message']}")


if __name__ == "__main__":
    print_table()
