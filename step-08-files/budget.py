import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["item", "category", "amount"]


def load_expenses(path=DATA_FILE):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as file:
        return [{**row, "amount": int(row["amount"])} for row in csv.DictReader(file)]


def save_expenses(expenses, path=DATA_FILE):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses, item, category, amount):
    expenses.append({"item": item, "category": category, "amount": amount})


if __name__ == "__main__":
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expenses from {DATA_FILE.name}")
    add_expense(expenses, "Groceries", "food", 6200)
    save_expenses(expenses)
    total = sum(expense["amount"] for expense in expenses)
    label = "expense" if len(expenses) == 1 else "expenses"
    print(f"Saved {len(expenses)} {label}, total KES {total:,}")
