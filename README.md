# Python path: from your first program to a deployed web API

The code for every step of the free **Python from beginner to expert** path on Ewoi Builds:
https://ewoibuilds.com/paths/python-beginner-to-expert

One project grows across the whole path: a **budget tracker in Kenyan shillings (KES)**. It starts as a
three-line script, becomes a command-line tool with a database and tests, and ends as a tested,
deployed web API built with FastAPI and PostgreSQL (SQLite first, at step 16).

## How to use the step folders

- Each `step-NN-...` folder is the project as it should look **after** that step's lesson.
- Do the lesson in your own folder first. Use the step folder to compare when you get stuck, or copy it
  to restart from a known good state.
- Every step README has the goal, the files, how to run it, an exercise, how to check your work, the Git
  commit to make, and an AI prompt that asks for a hint instead of the answer.

## What you need

- Python 3.10 or newer for steps 1 to 24, and 3.11 or newer for the FastAPI steps (25 to 28). The latest
  stable release on python.org is recommended.
- A code editor and a terminal. Git for saving each step.

## Steps

| Step | Folder | What you build | Stage |
|---|---|---|---|
| 1 | [`step-01-first-program`](step-01-first-program/) | Set up Python and write your first program | Beginner |
| 2 | [`step-02-values-and-types`](step-02-values-and-types/) | Values, variables and types | Beginner |
| 3 | [`step-03-strings-and-input`](step-03-strings-and-input/) | Strings and input | Beginner |
| 4 | [`step-04-decisions`](step-04-decisions/) | Decisions with if, elif and else | Beginner |
| 5 | [`step-05-loops`](step-05-loops/) | Loops: while and for | Beginner |
| 6 | [`step-06-lists-and-dictionaries`](step-06-lists-and-dictionaries/) | Lists and dictionaries | Beginner |
| 7 | [`step-07-functions`](step-07-functions/) | Functions | Beginner |
| 8 | [`step-08-files`](step-08-files/) | Reading and writing files | Beginner |
| 9 | [`step-09-errors`](step-09-errors/) | Errors and exceptions | Beginner |
| 10 | [`step-10-modules-and-packages`](step-10-modules-and-packages/) | Modules and packages | Intermediate |
| 11 | [`step-11-virtual-environments`](step-11-virtual-environments/) | Virtual environments and pip | Intermediate |
| 12 | [`step-12-classes-and-dataclasses`](step-12-classes-and-dataclasses/) | Classes and dataclasses | Intermediate |
| 13 | [`step-13-testing-with-pytest`](step-13-testing-with-pytest/) | Testing with pytest | Intermediate |
| 14 | [`step-14-comprehensions`](step-14-comprehensions/) | Comprehensions | Intermediate |
| 15 | [`step-15-json-csv-and-apis`](step-15-json-csv-and-apis/) | JSON, CSV and web APIs | Intermediate |
| 16 | [`step-16-sqlite`](step-16-sqlite/) | Storing data with sqlite3 | Intermediate |
| 17 | [`step-17-type-hints`](step-17-type-hints/) | Type hints | Advanced |
| 18 | [`step-18-packaging`](step-18-packaging/) | Packaging with pyproject.toml and Ruff | Advanced |
| 19 | [`step-19-iterators-and-generators`](step-19-iterators-and-generators/) | Iterators and generators | Advanced |
| 20 | [`step-20-decorators-and-context-managers`](step-20-decorators-and-context-managers/) | Decorators and context managers | Advanced |
| 21 | [`step-21-cli-and-logging`](step-21-cli-and-logging/) | A command-line tool with argparse and logging | Advanced |
| 22 | [`step-22-async-and-concurrency`](step-22-async-and-concurrency/) | Async and concurrency | Advanced |
| 23 | [`step-23-performance-and-profiling`](step-23-performance-and-profiling/) | Performance and profiling | Expert |
| 24 | [`step-24-security`](step-24-security/) | Security: secrets, validation and dependency audit | Expert |
| 25 | [`step-25-fastapi`](step-25-fastapi/) | A web API with FastAPI | Expert |
| 26 | [`step-26-testing-the-api`](step-26-testing-the-api/) | Testing the API | Expert |
| 27 | [`step-27-deployment`](step-27-deployment/) | Deploying the API | Expert |
| 28 | [`step-28-review-and-ship`](step-28-review-and-ship/) | Code review and shipping | Expert |

## Run the tests for a step

```
cd step-13-testing-with-pytest
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q
```

## Licence

MIT. Learn from it, copy it, build on it.
