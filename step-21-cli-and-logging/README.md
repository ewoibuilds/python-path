# Step 21 of 28: A command-line tool with argparse and logging

Stage: Advanced. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Turn the tracker into `budget add`, `budget report` and `budget import`, with logging instead of prints for diagnostics.

## Files

- `budget/cli.py`

Starts from: `step-20-decorators-and-context-managers`.

## Run it

```
budget add "Lunch" food 350
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Add a `--month` option to `report`.

## Check your work

`budget --help` lists every command; logs never contain full phone numbers.

## Save it with Git

```
git add .
git commit -m "Add argparse commands and logging"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Review my argparse help text for a beginner user. What is confusing? [paste]
