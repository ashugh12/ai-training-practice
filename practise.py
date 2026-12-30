#!/usr/bin/env python3
"""Practise AI training work. Needs Python 3.11 or newer, and nothing else.

  python practise.py              show the nine tasks and your progress
  python practise.py start 1      copy task 1 into my/
  python practise.py check 1      score your answer
"""
import json
import shutil
import sys
from pathlib import Path

from checks import CHECKS, Bad

HERE = Path(__file__).parent
TASKS = sorted(p for p in (HERE / "tasks").iterdir() if p.is_dir())
MINE = HERE / "my"


def find(number):
    hits = [t for t in TASKS if t.name.split("-")[0] == str(number).split("-")[0]]
    if not hits:
        sys.exit(f"There is no task {number}. Use a number from 1 to {len(TASKS)}.")
    return hits[0]


def title(task):
    return (task / "README.md").read_text(encoding="utf-8").splitlines()[0].lstrip("# ")


def progress():
    try:
        return json.loads((MINE / "progress.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def show():
    done = progress()
    print("\nPractise AI training work\n")
    for t in TASKS:
        n = t.name.split("-")[0]
        mark = f"{done[t.name]:>3}%" if t.name in done else ("open" if (MINE / t.name).exists() else "    ")
        print(f"  {n}  {mark}  {title(t)}")
    print("\nBegin with:  python practise.py start 1\n")


def start(number):
    task = find(number)
    to = MINE / task.name
    if to.exists():
        sys.exit(f"You already have {to.relative_to(HERE)}. Delete or rename that folder to begin again.")
    MINE.mkdir(exist_ok=True)
    shutil.copytree(task, to)
    print(f"Ready: my/{task.name}\nOpen my/{task.name}/README.md, do the work, then run:  python practise.py check {task.name[0]}")


def check(number, folder=None):
    task = find(number)
    mine = Path(folder) if folder else MINE / task.name
    if not mine.exists():
        sys.exit(f"Start it first:  python practise.py start {task.name[0]}")
    try:
        points = CHECKS[task.name](mine, HERE / "key")
    except Bad as e:
        sys.exit(f"I could not read your answer: {e}")
    good = sum(ok for ok, _ in points)
    score = round(100 * good / len(points))
    print(f"\n{title(task)}\n")
    for ok, text in points:
        print(f"  {'ok ' if ok else 'NO '} {text}")
    print(f"\nScore: {score}%  ({good} of {len(points)})")
    print("Real projects usually want every point.\n" if score < 100 else "All right. Now explain to a friend why each point matters.\n")
    if not folder:
        saved = progress()
        saved[task.name] = max(score, saved.get(task.name, 0))
        (MINE / "progress.json").write_text(json.dumps(saved, indent=1), encoding="utf-8")
    return score


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        show()
    elif a[0] == "start" and len(a) == 2:
        start(a[1])
    elif a[0] == "check" and len(a) in (2, 3):
        check(*a[1:])
    else:
        print(__doc__)
