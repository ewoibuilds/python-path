# Step 16 of 28: Storing data with sqlite3

Stage: Intermediate. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Move storage from CSV to SQLite with parameter placeholders, never string formatting.

## Files

- `budget/storage.py`

Starts from: `step-15-json-csv-and-apis`.

## Run it

```
python3 -m budget
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Add a query for this month's total per category with GROUP BY.

## Check your work

Data survives restarts and a name with a quote (O'Brien) saves safely.

## Save it with Git

```
git add .
git commit -m "Store expenses in SQLite"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Why are ? placeholders in sqlite3 safer than f-strings in SQL? Explain like I am new to SQL.
