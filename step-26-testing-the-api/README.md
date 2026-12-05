# Step 26 of 28: Testing the API

Stage: Expert. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

## Goal

Test every endpoint with FastAPI's TestClient against a throwaway PostgreSQL, so tests can never touch your real data.

## Files

| File | What it does |
|---|---|
| `tests/conftest.py` | Points the app at `TEST_DATABASE_URL`, refuses to run without it or if it equals `DATABASE_URL`, applies migrations and empties the table before each test |
| `tests/test_api.py` | Five tests: empty list, add, list after add, negative amount rejected, SQL-looking text stored as plain text |
| `requirements-dev.txt` | The app's packages plus pytest |

Starts from: `step-25-fastapi` (the `api/` and `migrations/` folders are the same).

## Run it

Start a separate, throwaway PostgreSQL just for tests. `--rm` deletes it, and its data, when it stops:

```
docker run -d --rm --name budget-test-db -e POSTGRES_PASSWORD=test-only -p 127.0.0.1:5433:5432 postgres:18
pip install -r requirements-dev.txt
TEST_DATABASE_URL=postgresql://postgres:test-only@localhost:5433/postgres python3 -m pytest -q
```

`test-only` is a throwaway password for a database that exists for a few minutes on your laptop; never use it for anything real. Expected output:

```
.....                                                                    [100%]
5 passed
```

Stop the test database with `docker stop budget-test-db`.

## Exercise

Add a test for adding an expense with a missing field (expect 422).

## Check your work

Tests pass, and running `pytest` without `TEST_DATABASE_URL` stops with a clear message instead of touching any database.

## Save it with Git

```
git add .
git commit -m "Add API tests against a throwaway PostgreSQL"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> List the failure cases my API tests are missing. Do not write them: [paste tests].
