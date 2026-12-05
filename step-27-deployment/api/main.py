"""Step 27: the budget tracker API, ready to deploy."""

from contextlib import asynccontextmanager
from datetime import date
from decimal import Decimal
from typing import Annotated

import psycopg
from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field

from api.db import get_conn, migrate


@asynccontextmanager
async def lifespan(app: FastAPI):
    migrate()
    yield


app = FastAPI(title="Budget tracker", lifespan=lifespan)
Conn = Annotated[psycopg.Connection, Depends(get_conn)]


class ExpenseIn(BaseModel):
    spent_on: date
    category: str = Field(min_length=1, max_length=40)
    description: str = Field(min_length=1, max_length=200)
    amount_kes: Decimal = Field(gt=0, max_digits=12, decimal_places=2)


class Expense(ExpenseIn):
    id: int


@app.get("/expenses")
def list_expenses(conn: Conn) -> list[Expense]:
    rows = conn.execute(
        "SELECT id, spent_on, category, description, amount_kes FROM expenses ORDER BY spent_on, id"
    ).fetchall()
    return [Expense(**row) for row in rows]


@app.post("/expenses", status_code=201)
def add_expense(expense: ExpenseIn, conn: Conn) -> Expense:
    # Values go in as parameters (%s), never glued into the SQL text.
    row = conn.execute(
        "INSERT INTO expenses (spent_on, category, description, amount_kes) VALUES (%s, %s, %s, %s) "
        "RETURNING id, spent_on, category, description, amount_kes",
        (expense.spent_on, expense.category, expense.description, expense.amount_kes),
    ).fetchone()
    return Expense(**row)


@app.get("/health")
def health(conn: Conn) -> dict[str, str]:
    conn.execute("SELECT 1")
    return {"status": "ok"}
