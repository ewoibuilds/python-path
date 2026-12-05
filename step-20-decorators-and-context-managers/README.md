# Step 20 of 28: Decorators and context managers

Stage: Advanced. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Write a timing decorator and a context manager that opens and commits the database safely.

## Files

- `budget/storage.py`

Starts from: `step-19-iterators-and-generators`.

## Run it

```
python -m pytest -q
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Make the context manager roll back when an exception happens.

## Check your work

A failed import leaves no half-saved rows.

## Save it with Git

```
git add .
git commit -m "Add a transaction context manager"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Explain what happens line by line when my `with` block raises an error: [paste].
