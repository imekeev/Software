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


if __name__ == "__main__":
    unittest.main()