name = input("Your name: ").strip().title()
income_text = input("Monthly income in KES: ").strip().replace(",", "")
monthly_income = int(income_text)

rent = int(input("Rent in KES: ").replace(",", ""))
food = int(input("Food in KES: ").replace(",", ""))

spent = rent + food
left = monthly_income - spent

print()
print(f"Budget for {name}".upper())
print(f"Income: KES {monthly_income:,}")
print(f"Spent:  KES {spent:,}")
print(f"Left:   KES {left:,}")
