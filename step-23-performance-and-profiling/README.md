# Step 23 of 28: Performance and profiling

Stage: Expert. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Measure before optimising: timeit, cProfile, and the profiling package in Python 3.15.

## Files

- `benchmarks/import_bench.py`

Starts from: `step-22-async-and-concurrency`.

## Run it

```
python -m cProfile -s cumtime -m budget import big.csv
```

On Windows, type `python` where these steps say `python3`.

## Exercise

Find the slowest function in the import and make it faster, with numbers before and after.

## Check your work

You can name the slowest function from profiler output.

## Save it with Git

```
git add .
git commit -m "Profile and speed up the import"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> Here is my profiler output: [paste]. Which line should I look at first, and why? Do not rewrite my code.
