# Step 15 of 28: JSON, CSV and web APIs

Stage: Intermediate. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Export to JSON, import a bank or M-Pesa style CSV statement, and read JSON from a web API with urllib.

## Files

- `budget/importers.py`

Starts from: `step-14-comprehensions`.

## Run it

```
python3 -m budget import statement.csv
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Import a CSV with different column names by mapping them.

## Check your work

Importing the sample statement adds its rows once, not twice.

## Save it with Git

```
git add .
git commit -m "Import statements and export JSON"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> My JSON export fails with 'Object of type Expense is not JSON serializable'. Give me a hint, not the fix.
