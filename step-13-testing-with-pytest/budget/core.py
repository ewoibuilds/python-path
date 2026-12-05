from dataclasses import dataclass


@dataclass
class Expense:
    item: str
    category: str
    amount: int


def parse_amount(text):
    """Turn text like 'KES 6,200' into a positive whole number of shillings."""
    cleaned = text.strip().removeprefix("KES").replace(",", "").strip()
    try:
        amount = int(cleaned)
    except ValueError:
        raise ValueError("use digits only") from None
    if amount <= 0:
        raise ValueError("amount must be more than zero")
    return amount


def totals_by_category(expenses):
    totals = {}
    for expense in expenses:
        totals[expense.category] = totals.get(expense.category, 0) + expense.amount
    return totals
