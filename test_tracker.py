# test_tracker.py
import unittest
from tracker import add_expense, total_by_category


class TestExpenseTracker(unittest.TestCase):
    def test_add_and_filter_total(self):
        items = []
        items = add_expense(items, 1200, "food")
        items = add_expense(items, 500, "transport")
        self.assertEqual(total_by_category(items), 1700.0)
        self.assertEqual(total_by_category(items, "food"), 1200.0)

    def test_category_whitespace_normalization(self):
        items = add_expense([], 300, "  food  ")
        self.assertEqual(total_by_category(items, "food"), 300.0)

    def test_reject_bool_and_non_finite_amounts(self):
        for bad_amount in (True, False, float("nan"), float("inf"), float("-inf"), 0, -10):
            with self.subTest(amount=bad_amount):
                with self.assertRaises(ValueError):
                    add_expense([], bad_amount, "food")


if __name__ == "__main__":
    unittest.main()