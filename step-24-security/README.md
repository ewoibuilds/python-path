# Step 24 of 28: Security: secrets, validation and dependency audit

Stage: Expert. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Keep secrets in environment variables, validate every input, use the secrets module for tokens, and run pip-audit.

## Files

- `budget/config.py`

Starts from: `step-23-performance-and-profiling`.

## Run it

```
pip-audit -r requirements.txt
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Make the app refuse to start when a required secret is missing or too short.

## Check your work

pip-audit reports no known vulnerabilities; no secret is in Git history.

## Save it with Git

```
git add .
git commit -m "Add config checks and a dependency audit"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Act as a security reviewer. Ask me five questions about how my app handles secrets and input.
