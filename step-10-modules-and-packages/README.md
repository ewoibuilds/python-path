# Step 10 of 28: Modules and packages

Stage: Intermediate. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Split the code into a `budget` package with `core.py`, `storage.py` and `__main__.py`.

## Files

- `budget/__init__.py`
- `budget/__main__.py`

Starts from: `step-09-errors`.

## Run it

```
python3 -m budget
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Move parse_amount into `budget/core.py` and import it in `__main__.py`.

## Check your work

`python3 -m budget` runs from the step folder.

## Save it with Git

```
git add .
git commit -m "Split the tracker into a package"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Explain the difference between running python3 budget/__main__.py and python3 -m budget, simply.
