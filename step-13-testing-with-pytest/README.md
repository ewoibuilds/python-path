# Step 13 of 28: Testing with pytest

Stage: Intermediate. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Working code: run it, then do the exercise.

## Goal

Write tests for parse_amount and totals_by_category, including bad input.

## Files

- `budget/core.py`
- `tests/test_core.py`
- `requirements-dev.txt`

Starts from: `step-12-classes-and-dataclasses`.

## Run it

```
pip install -r requirements-dev.txt
python -m pytest -q
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Add a test proving that 12.5 is rejected, then a test for an empty expense list.

## Check your work

`10 passed`.

## Save it with Git

```
git add .
git commit -m "Add pytest tests for amounts and totals"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Here is my function: [paste]. Suggest edge cases I should test, but do not write the tests.
