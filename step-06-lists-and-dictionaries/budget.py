expenses = [
    {"item": "Rent", "category": "housing", "amount": 15000},
    {"item": "Groceries", "category": "food", "amount": 6200},
    {"item": "Matatu fare", "category": "transport", "amount": 3000},
    {"item": "Lunch", "category": "food", "amount": 2300},
    {"item": "Airtime and data", "category": "phone", "amount": 1500},
]

totals = {}
for expense in expenses:
    category = expense["category"]
    totals[category] = totals.get(category, 0) + expense["amount"]

print(f"{len(expenses)} expenses")
for category, amount in sorted(totals.items(), key=lambda pair: pair[1], reverse=True):
    print(f"  {category:<10} KES {amount:>7,}")

biggest = max(expenses, key=lambda expense: expense["amount"])
print(f"Biggest single expense: {biggest['item']} (KES {biggest['amount']:,})")
