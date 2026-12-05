# Step 11 of 28: Virtual environments and pip

Stage: Intermediate. Lesson: coming soon (follow the path at https://ewoibuilds.com/paths/python-beginner-to-expert)

Starter: the plan and starter files. Build it with the lesson, then compare with the next step folder when it is published.

## Goal

Create `.venv`, install a package, pin it in requirements.txt, and keep `.venv` out of Git.

## Files

- `requirements.txt`

Starts from: `step-10-modules-and-packages`.

## Run it

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows (PowerShell) activate with `.venv\Scripts\Activate.ps1` instead of the `source` line.

On Windows, type `python` where these steps say `python3`.

## Exercise

Recreate the environment from scratch using only requirements.txt.

## Check your work

`pip list` inside the venv shows only what you installed.

## Save it with Git

```
git add .
git commit -m "Add a virtual environment and pinned requirements"
```

## Stuck?

Paste this into your AI assistant (it asks for a hint, so you still learn):

> I activated my venv but pip installs go elsewhere. Here is `which python` and `pip --version`: [paste]. Help me find why.
