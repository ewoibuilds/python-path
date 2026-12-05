"""Step 26: test every endpoint against a throwaway PostgreSQL."""

CHAPATI = {"spent_on": "2026-11-28", "category": "food", "description": "Chapati x4", "amount_kes": "120"}


def test_list_starts_empty(client):
    response = client.get("/expenses")
    assert response.status_code == 200
    assert response.json() == []


def test_add_expense_returns_it_with_an_id(client):
    response = client.post("/expenses", json=CHAPATI)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["amount_kes"] == "120.00"


def test_added_expense_appears_in_the_list(client):
    client.post("/expenses", json=CHAPATI)
    assert [e["description"] for e in client.get("/expenses").json()] == ["Chapati x4"]


def test_negative_amount_is_rejected(client):
    response = client.post("/expenses", json={**CHAPATI, "amount_kes": "-5"})
    assert response.status_code == 422


def test_text_that_looks_like_sql_is_stored_as_plain_text(client):
    sneaky = "x'); DROP TABLE expenses; --"
    client.post("/expenses", json={**CHAPATI, "description": sneaky})
    assert client.get("/expenses").json()[0]["description"] == sneaky
