import pytest

from budget.core import Expense, parse_amount, totals_by_category


@pytest.mark.parametrize(
    ("text", "expected"),
    [("6200", 6200), ("6,200", 6200), ("KES 6,200", 6200), ("  150 ", 150)],
)
def test_parse_amount_accepts_common_formats(text, expected):
    assert parse_amount(text) == expected


@pytest.mark.parametrize("text", ["", "abc", "0", "-50", "12.5"])
def test_parse_amount_rejects_bad_input(text):
    with pytest.raises(ValueError):
        parse_amount(text)


def test_totals_by_category_adds_amounts_per_category():
    expenses = [
        Expense("Groceries", "food", 6200),
        Expense("Lunch", "food", 2300),
        Expense("Matatu fare", "transport", 3000),
    ]
    assert totals_by_category(expenses) == {"food": 8500, "transport": 3000}
