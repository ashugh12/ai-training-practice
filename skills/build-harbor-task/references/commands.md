# The commands, and when to use them

Add `--help` to any of them. Without Docker on the computer, most of them can use a cloud box with `-e`, for example `-e daytona` or `-e modal`. That needs an account there.

## Free

| Command | When |
|---|---|
| `uv tool install harbor` or `pip install harbor` | Once |
| `harbor init name/task --task` | Begin. Add `--steps 3` for a task in steps |
| `harbor task start-env -p TASK -e docker -a -i` | Walk around in the box yourself |
| `harbor lint TASK` | After each change. Finds mistakes without starting a box |
| `harbor run -p TASK -a oracle` | Runs your solution. Must get 1 |
| `harbor run -p TASK -a oracle --ae SOLUTION=2` | Runs your second solution, if `solve.sh` reads that name |
| `harbor run -p TASK -a nop` | Runs nobody. Must get 0 |
| `harbor view jobs` | Look at each try: steps, files, logs |
| `harbor job regrade jobs/JOB -p TASK` | You changed only the tests. Needs the second box |

## Costs money, so ask first

| Command | When |
|---|---|
| `harbor run -p TASK -a claude-code -m anthropic/claude-haiku-4-5 -k 3` | Three tries by a real agent |
| `harbor check TASK` | An AI reads your task and marks it against a checklist |
| `harbor analyze jobs/JOB` | An AI reads the tries, and looks for cheats and unclear rules |

Agents need a key, for example `ANTHROPIC_API_KEY`, in the terminal. Never write a key into a task file.

## Puts work online, so ask first

| Command | When |
|---|---|
| `harbor publish TASK` | Private on Harbor Hub. With `--public`, everybody sees it, with the solution |
| `harbor upload jobs/JOB` | Shares the results of a job |

## Good to know

- Harbor sends usage events to its makers. `HARBOR_TELEMETRY=off` in front of a command stops this.
- `jobs/` holds everything from each run. Do not put it into Git.
- `-k` is how many tries per task, `-n` is how many at the same time.

## If something fails

1. **Your own solution gets 0.** Read the test output with `harbor view jobs`. Most often a file is missing under `artifacts`, or a path is not absolute.
2. **Doing nothing gets 1.** The test file is still the empty one, or it never fails.
3. **No reward at all.** `test.sh` stopped before it wrote the number.
4. **The box does not build.** Build it alone: `docker build environment`.
5. **It works here and not elsewhere.** A package has no exact version, or something is downloaded during the test.

All options: https://www.harborframework.com/docs
