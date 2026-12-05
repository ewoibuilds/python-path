# Step 28 of 28: Code review and shipping

Stage: Expert. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Review the whole project like a senior engineer: tests, lint, security, README, then tag v1.0.

## Files

- `REVIEW.md`
- `README.md`

Starts from: `step-27-deployment`.

## Run it

```
ruff check . && python -m pytest -q && pip-audit
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Open a pull request on your own repo and review it with the checklist.

## Check your work

All checks pass and the README lets a stranger run the project.

## Save it with Git

```
git add .
git commit -m "Ship version 1.0"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Review my pull request description and diff summary like a senior engineer. Ask questions before giving opinions: [paste].
