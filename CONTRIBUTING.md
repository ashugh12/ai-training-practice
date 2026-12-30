# Add or repair a task

## One rule above all

**Never add anything from a paid project.** No task text, no guidelines, no screenshots, no "similar" copy. Most platforms forbid it, and it can cost you your account. If you are not sure, leave it out. Write something new from your own field.

## What a task needs

1. A folder in `tasks/` with a `README.md`: the job, the time, what to do, what to watch out for.
2. An answer file that is empty or wrong at the start.
3. A key in `key/`, and a function in `checks.py` that gives back a list of `(passed, what was checked)`.
4. A perfect answer in `tests/good/`. It must score 100, and the untouched task must not pass.

Only made-up names, pictures and numbers. Only what comes with Python, so that nobody has to install anything.

```sh
python -m unittest discover tests
```

Use short sentences and simple words. Many readers do not speak English at home.
