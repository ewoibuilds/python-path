def total_spent(expenses):
    """Return the sum of every expense amount in KES."""
    return sum(expense["amount"] for expense in expenses)


def totals_by_category(expenses):
    """Return a dict of category name to total KES spent."""
    totals = {}
    for expense in expenses:
        totals[expense["category"]] = totals.get(expense["category"], 0) + expense["amount"]
    return totals


def advice(income, spent):
    """Return one line of advice based on how much of the income is spent."""
    if spent > income:
        return f"Over budget by KES {spent - income:,}."
    if spent / income > 0.9:
        return "Careful: more than 90% spent."
    return "On track."


def report(income, expenses):
    spent = total_spent(expenses)
    print(f"Income: KES {income:,}  Spent: KES {spent:,}  Left: KES {income - spent:,}")
    for category, amount in totals_by_category(expenses).items():
        print(f"  {category:<10} KES {amount:>7,}")
    print(advice(income, spent))


if __name__ == "__main__":
    sample = [
        {"item": "Rent", "category": "housing", "amount": 15000},
        {"item": "Groceries", "category": "food", "amount": 6200},
        {"item": "Matatu fare", "category": "transport", "amount": 3000},
    ]
    report(45000, sample)
