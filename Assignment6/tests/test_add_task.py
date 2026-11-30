"""Unit tests for add_task (validator, core logic and formatter via the service)."""

import unittest

from task_tracker.service import add_task


class TestAddTask(unittest.TestCase):
    def setUp(self):
        self.initial = [
            {"id": 1, "title": "Lab 6", "priority": "high", "due_days": 1, "status": "open"}
        ]

    def test_tc01_normal_creation(self):
        res, next_store = add_task(self.initial, "Read paper", "medium", 5)
        self.assertTrue(res["ok"])
        self.assertEqual(len(next_store), 2)
        self.assertEqual(res["task"]["id"], 2)

    def test_tc02_min_boundary_zero_days(self):
        res, _ = add_task(self.initial, "Today task", "low", 0)
        self.assertTrue(res["ok"])

    def test_tc03_max_boundary_365_days(self):
        res, _ = add_task(self.initial, "Annual check", "low", 365)
        self.assertTrue(res["ok"])

    def test_tc04_above_max_due_days(self):
        res, next_store = add_task(self.initial, "Far task", "low", 366)
        self.assertFalse(res["ok"])
        self.assertEqual(res["code"], "DUE_DAYS_OUT_OF_RANGE")
        self.assertEqual(len(next_store), 1)

    def test_tc05_empty_title(self):
        res, _ = add_task(self.initial, "   ", "high", 3)
        self.assertFalse(res["ok"])
        self.assertEqual(res["code"], "EMPTY_TITLE")

    def test_tc06_invalid_priority(self):
        res, _ = add_task(self.initial, "Task X", "urgent", 2)
        self.assertFalse(res["ok"])
        self.assertEqual(res["code"], "INVALID_PRIORITY")

    def test_tc07_duplicate_task(self):
        res, next_store = add_task(self.initial, "lab 6", "high", 1)
        self.assertFalse(res["ok"])
        self.assertEqual(res["code"], "DUPLICATE_TITLE")
        self.assertEqual(len(next_store), 1)

    def test_tc08_negative_due_days_error_message(self):
        res, _ = add_task(self.initial, "Past task", "low", -5)
        self.assertFalse(res["ok"])
        self.assertIn("0..365", res["message"])

    def test_tc09_boolean_due_days_rejected(self):
        for value in (True, False):
            res, _ = add_task(self.initial, "Bool task", "low", value)
            self.assertEqual(res["code"], "INVALID_DUE_DAYS")

    def test_tc10_title_exceeding_100_chars_rejected(self):
        res, _ = add_task(self.initial, "A" * 101, "low", 10)
        self.assertEqual(res["code"], "TITLE_TOO_LONG")
        res, _ = add_task(self.initial, "A" * 100, "low", 10)
        self.assertTrue(res["ok"])

    def test_tc11_duplicate_matches_collapsed_internal_whitespace(self):
        store = [{"id": 1, "title": "Lab   6", "priority": "high", "due_days": 1, "status": "open"}]
        res, next_store = add_task(store, "Lab 6", "high", 1)
        self.assertEqual(res["code"], "DUPLICATE_TITLE")
        self.assertEqual(len(next_store), 1)

    def test_tc12_new_id_does_not_collide_with_existing_ids(self):
        store = [
            {"id": 1, "title": "A", "priority": "low", "due_days": 1, "status": "open"},
            {"id": 3, "title": "B", "priority": "low", "due_days": 1, "status": "open"},
        ]
        res, next_store = add_task(store, "C", "low", 1)
        self.assertEqual(res["task"]["id"], 4)
        self.assertEqual(len({t["id"] for t in next_store}), 3)

    def test_tc13_failed_call_does_not_mutate_caller_list(self):
        snapshot = [dict(t) for t in self.initial]
        add_task(self.initial, "", "low", 1)
        add_task(self.initial, "lab 6", "low", 1)
        self.assertEqual(self.initial, snapshot)

    def test_tc14_output_is_html_escaped(self):
        res, _ = add_task(self.initial, "<script>alert(1)</script>", "low", 1)
        self.assertTrue(res["ok"])
        self.assertNotIn("<script>", res["message"])
        self.assertIn("&lt;script&gt;", res["task"]["title"])


if __name__ == "__main__":
    unittest.main()
