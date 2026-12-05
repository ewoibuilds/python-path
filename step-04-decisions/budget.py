monthly_income = int(input("Monthly income in KES: ").replace(",", ""))
spent = int(input("Total spent this month in KES: ").replace(",", ""))

left = monthly_income - spent
share_spent = spent / monthly_income

print(f"Left: KES {left:,}")

if left < 0:
    print(f"Over budget by KES {-left:,}. Cut one expense this week.")
elif share_spent > 0.9:
    print("Careful: you have spent more than 90% of your income.")
elif share_spent > 0.7:
    print("On track, but watch the next big expense.")
else:
    print("Well done: you are keeping more than 30% of your income.")
