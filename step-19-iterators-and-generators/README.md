# Step 19 of 28: Iterators and generators

Stage: Advanced. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Stream a large statement line by line with a generator instead of loading it all.

## Files

- `budget/importers.py`

Starts from: `step-18-packaging`.

## Run it

```
python -m pytest -q
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Write a generator that yields only one month's rows.

## Check your work

A 100,000-row file imports without loading everything into memory.

## Save it with Git

```
git add .
git commit -m "Stream statements with generators"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Quiz me on the difference between return and yield with three short examples.
