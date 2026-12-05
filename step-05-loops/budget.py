monthly_income = int(input("Monthly income in KES: ").replace(",", ""))

total = 0
count = 0
print("Enter each expense in KES. Press Enter on an empty line to finish.")

while True:
    text = input("Expense: ").strip().replace(",", "")
    if text == "":
        break
    total += int(text)
    count += 1

print(f"{count} expenses, total KES {total:,}")
print(f"Left: KES {monthly_income - total:,}")

print("Weekly limit if you split what is left over 4 weeks:")
for week in range(1, 5):
    print(f"  Week {week}: KES {(monthly_income - total) // 4:,}")
