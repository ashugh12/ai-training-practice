#!/usr/bin/env python3
"""Prove that a Harbor task is sound: right solutions get 1, doing nothing and each wrong solution get 0.

    python prove.py path/to/task                  lint, solution, nothing, and all of wrong/*.sh
    python prove.py path/to/task --solutions 2    also runs the solution with SOLUTION=2
    python prove.py path/to/task -e daytona       another kind of box

It works on a copy, uses no AI model and publishes nothing. It needs Harbor and Docker, and Python 3.11 or newer.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def harbor(*args):
    env = {**os.environ, "HARBOR_TELEMETRY": "off"}
    return subprocess.run(["harbor", *map(str, args)], env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def reward(task, jobs, box, agent, name, *more):
    """Runs one trial. Gives back its reward, or None if there is none, and the output."""
    done = harbor("run", "-p", task, "-a", agent, "-e", box, "-o", jobs, "--job-name", name, "-y", "-q", *more)
    for file in (jobs / name).glob("*/result.json"):
        rewards = (json.loads(file.read_text()).get("verifier_result") or {}).get("rewards") or {}
        if rewards:
            return min(rewards.values()) if agent == "oracle" and not name.startswith("wrong") else max(rewards.values()), done.stdout
    return None, done.stdout


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("task", type=Path)
    ask.add_argument("-e", "--env", default="docker")
    ask.add_argument("--solutions", type=int, default=1, help="how many right solutions solve.sh knows (SOLUTION=2, 3, ...)")
    a = ask.parse_args()
    task = a.task.resolve()
    if not (task / "task.toml").is_file():
        sys.exit(f"{task} has no task.toml, so it is not a Harbor task")
    if not (task / "solution" / "solve.sh").is_file():
        sys.exit("This check needs solution/solve.sh. Steps and Windows tasks are not supported here.")
    if not shutil.which("harbor"):
        sys.exit("Harbor is not installed. Run: pip install harbor")

    bad = 0

    def line(name, want, got, note=""):
        nonlocal bad
        ok = got == want
        bad += not ok
        print(f"{'ok  ' if ok else 'BAD '} {name:<34} wanted {want}, got {'no reward' if got is None else got}{'  ' + note if note else ''}", flush=True)
        return ok

    with tempfile.TemporaryDirectory(prefix="prove-") as tmp:
        work, jobs = Path(tmp) / task.name, Path(tmp) / "jobs"
        shutil.copytree(task, work, ignore=shutil.ignore_patterns("jobs", ".git"))
        wrong = sorted((task / "wrong").glob("*.sh"))
        shutil.rmtree(work / "wrong", ignore_errors=True)

        lint = harbor("lint", work)
        if not line("lint", "clean", "clean" if lint.returncode == 0 else "findings"):
            print(lint.stdout)

        def run(want, label, agent, name, *more):
            got, out = reward(work, jobs, a.env, agent, name, *more)
            if not line(label, want, got) and got is None:
                print("\n".join(out.splitlines()[-15:]))

        run(1, "your solution", "oracle", "right-1")
        for n in range(2, a.solutions + 1):
            run(1, f"solution {n}", "oracle", f"right-{n}", "--ae", f"SOLUTION={n}")
        run(0, "doing nothing", "nop", "nothing")
        solve = work / "solution" / "solve.sh"
        for script in wrong:
            shutil.copy(script, solve)
            solve.chmod(0o755)
            run(0, f"wrong: {script.stem}", "oracle", f"wrong-{script.stem}")

    if len(wrong) < 3:
        bad += 1
        print(f"BAD  {len(wrong)} wrong solutions in wrong/. Write at least three, each with one real mistake.")
    print("\nThe task holds." if not bad else f"\n{bad} to repair.")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
