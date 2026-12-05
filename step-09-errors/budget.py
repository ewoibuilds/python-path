def parse_amount(text):
    """Turn text like '6,200' into a positive whole number of shillings."""
    cleaned = text.strip().replace(",", "").removeprefix("KES").strip()
    try:
        amount = int(cleaned)
    except ValueError:
        raise ValueError("use digits only") from None
    if amount <= 0:
        raise ValueError("amount must be more than zero")
    return amount


def ask_amount(prompt):
    while True:
        text = input(prompt)
        try:
            return parse_amount(text)
        except ValueError as error:
            print(f"  '{text}' is not a valid amount ({error}). Try again, for example 6,200")


if __name__ == "__main__":
    amount = ask_amount("Expense in KES: ")
    print(f"Saved: KES {amount:,}")
