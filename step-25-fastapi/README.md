# Step 25 of 28: A web API with FastAPI and PostgreSQL

Stage: Expert. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

## Goal

Serve the tracker as a JSON API with FastAPI, stored in PostgreSQL: list and add endpoints with validation. Step 16 used SQLite (one file, nothing to install); real services use a database server, and PostgreSQL is the usual choice for Python web APIs.

## Files

| File | What it does |
|---|---|
| `compose.yaml` | Starts PostgreSQL 18 in Docker, reachable only from this computer |
| `.env.example` | The settings you copy to `.env` (never committed) |
| `migrations/001_create_expenses.sql` | The table, as plain SQL. Each file runs once, in name order |
| `api/db.py` | Connects with psycopg 3 and applies migrations |
| `api/main.py` | The FastAPI app: `GET /expenses`, `POST /expenses` |
| `requirements.txt` | FastAPI and psycopg, pinned |

Starts from: `step-24-security`.

## Run it

```
cp .env.example .env
python3 -c "import secrets; print(secrets.token_urlsafe(24))"
```

Put the printed value in `.env` in place of both `changeme-generate-a-real-one` placeholders. Then:

```
docker compose up -d
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
set -a; source .env; set +a
fastapi dev api/main.py
```

`docker compose up` refuses to start until `POSTGRES_PASSWORD` is set: that is deliberate, so no database ever runs on a guessable password. `set -a; source .env; set +a` loads the settings into your terminal. On Windows, use WSL (Ubuntu) for these commands.

Open http://127.0.0.1:8000/docs, add an expense, then list it.

## Safety

Every value goes into SQL as a parameter (`%s` with a tuple), never glued into the SQL text, so text that looks like SQL is stored as plain text. See the lesson "Hash passwords properly" and "Web vulnerabilities explained" for why.

## Using MySQL instead?

The same design works with MySQL 9.7: run the `mysql:9.7` image in `compose.yaml`, use the PyMySQL or mysqlclient driver (both follow Python's DB-API, with `%s` placeholders), and change `GENERATED ALWAYS AS IDENTITY` to `AUTO_INCREMENT` in the migration.

## Exercise

Add `GET /report?month=2026-11` that returns the total per category for one month. Use `GROUP BY` and pass the month as a parameter.

## Check your work

- `/docs` lists every endpoint.
- A negative amount returns 422.
- `docker compose exec db psql -U budget -d budget -c "SELECT * FROM schema_migrations;"` shows `001_create_expenses.sql`.

## Save it with Git

```
git add .
git commit -m "Serve the tracker as a FastAPI API on PostgreSQL"
```

`.env` stays out of Git because `.gitignore` lists it.

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> I am building a FastAPI app with psycopg 3 and PostgreSQL 18. My endpoint returns [status]. Here is the request, the response and my query: [paste, with any passwords removed]. Help me read the error step by step; do not rewrite my code.
