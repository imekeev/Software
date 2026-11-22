# tracker.py
import math


def _normalize_category(category: str) -> str:
    return category.strip()


def add_expense(expenses: list[dict], amount: float, category: str) -> list[dict]:
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise ValueError("Amount must be a valid finite number")
    value = float(amount)
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Amount must be a positive finite number")
    clean_category = _normalize_category(category) or "general"
    return [*expenses, {"amount": value, "category": clean_category}]


def total_by_category(expenses: list[dict], category: str | None = None) -> float:
    if category is None:
        return sum(item["amount"] for item in expenses)
    target = _normalize_category(category)
    return sum(item["amount"] for item in expenses if item["category"] == target)