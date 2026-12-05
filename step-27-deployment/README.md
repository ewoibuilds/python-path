# Step 27 of 28: Deploying the API

Stage: Expert. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

## Goal

Run the API and PostgreSQL together in production mode: settings from the environment, a health endpoint that checks the database, and a container image that runs as a normal user.

## Files

| File | What it does |
|---|---|
| `Dockerfile` | Builds the API image on `python:3.15-slim`, runs as user `app`, starts `fastapi run` |
| `.dockerignore` | Keeps `.env`, tests and caches out of the image |
| `compose.yaml` | Runs `db` (PostgreSQL 18, with a health check) and `api`; the API waits until the database is ready |
| `.env.example` | The one required setting, `POSTGRES_PASSWORD`, with a placeholder that does not work |
| `api/main.py` | Adds `GET /health`, which runs `SELECT 1` against the database |

Starts from: `step-26-testing-the-api`.

## Run it

```
cp .env.example .env
python3 -c "import secrets; print(secrets.token_urlsafe(24))"
```

Put the printed value in `.env`, then:

```
docker compose up -d --build
curl http://127.0.0.1:8000/health
```

Expected: `{"status":"ok"}`. The database is not published to the outside at all; only the API port is, and only on this computer (`127.0.0.1`). On a real server, put a reverse proxy with HTTPS in front of it.

## Exercise

Stop the database (`docker compose stop db`) and call `/health` again. What happens, and why is that what a monitoring tool wants to see?

## Check your work

- `/health` returns `{"status":"ok"}` while both are running.
- `docker compose exec api whoami` prints `app`, not `root`.
- `docker compose config` fails with a clear message if `.env` is missing.

## Save it with Git

```
git add .
git commit -m "Prepare the API for deployment"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> My container starts but /health fails. Here is `docker compose logs api` (passwords removed): [paste]. Help me find the cause step by step.
