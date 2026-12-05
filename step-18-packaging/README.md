# Step 18 of 28: Packaging with pyproject.toml and Ruff

Stage: Advanced. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Describe the project in pyproject.toml, install it editable, and lint and format with Ruff.

## Files

- `pyproject.toml`

Starts from: `step-17-type-hints`.

## Run it

```
pip install -e .
budget --help
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Add a `budget` console script entry point.

## Check your work

`ruff check .` and `ruff format --check .` pass.

## Save it with Git

```
git add .
git commit -m "Package the tracker with pyproject.toml"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Explain each table in my pyproject.toml in one line each: [paste].
