# tracker.py
def add_expense(expenses: list[dict], amount: float, category: str) -> list[dict]:
    if amount <= 0:
        raise ValueError("Amount must be positive")
    clean_category = category.strip() or "general"
    return [*expenses, {"amount": float(amount), "category": clean_category}]


def total_by_category(expenses: list[dict], category: str | None = None) -> float:
    if category is None:
        return sum(item["amount"] for item in expenses)
    target = category.strip()
    return sum(item["amount"] for item in expenses if item["category"] == target)