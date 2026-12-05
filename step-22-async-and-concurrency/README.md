# Step 22 of 28: Async and concurrency

Stage: Advanced. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Fetch several exchange rates at once with asyncio, and learn when threads, processes or the free-threaded build help.

## Files

- `budget/rates.py`

Starts from: `step-21-cli-and-logging`.

## Run it

```
python -m pytest -q
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Add a timeout so one slow source cannot block the report.

## Check your work

Three fetches finish in about the time of the slowest one.

## Save it with Git

```
git add .
git commit -m "Fetch rates concurrently"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Given my task (reading files vs calling web APIs vs heavy maths), which of asyncio, threads or processes fits, and why?
