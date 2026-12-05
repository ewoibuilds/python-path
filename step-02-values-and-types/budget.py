name = "Amina"
monthly_income = 45000
rent = 15000
food = 8500
transport = 4200
savings_goal = 0.10

spent = rent + food + transport
left = monthly_income - spent
to_save = monthly_income * savings_goal

print(f"Budget for {name}")
print(f"Income:  KES {monthly_income:,}")
print(f"Spent:   KES {spent:,}")
print(f"Left:    KES {left:,}")
print(f"Save 10%: KES {to_save:,.2f}")
print(type(name), type(monthly_income), type(savings_goal))
