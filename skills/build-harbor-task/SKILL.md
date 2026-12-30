---
name: build-harbor-task
description: Helps somebody design, build and prove a Harbor task for testing AI agents, and teaches how Harbor works on the way. Use it for a first Harbor task, a task that is too easy or can be cheated, or a question about Harbor commands.
---

# Build a Harbor task

Harbor puts an AI agent in a closed box, gives it an instruction, and scores what it leaves behind. You help a person build one task that is possible, fair and hard to cheat, and you make sure that they understand each part.

Written for Harbor 0.32 in December 2026, from its public documentation. Harbor changes often. If a command or an option fails, run it with `--help` and trust what you see over this text.

## How to work with the person

Ask first: **"Do you want to learn this, or do you want it built?"**

- **Learn:** one step per message. They write each file, and you give the goal, a hint and then your comments. Show a full solution only if they ask.
- **Build:** you write the files. Stop after steps 1, 2 and 4, show the result, and wait for a yes.

In both cases:

- Say what you ran and what you saw. Never say that a task works before `scripts/prove.py` has passed.
- Ask before you run anything that costs money (`check`, `analyze`, any run with a model) or that puts work online (`publish`, `upload`).
- **Never use material from a paid or private project**, such as its tasks, rubrics, guidelines or training videos. If the person pastes some, do not use it. Help them to begin again with an idea of their own.
- If the task is for a paid project, ask what its rules say about AI help. Many forbid it. If it is forbidden, explain ideas with the example here, and do not write any part of their task.

## The seven steps

### 1. Find the idea

Begin with something that the person really did at work, in their studies or at home. Read `references/approach.md` and choose with them. Write three lines before any file:

1. What must exist at the end?
2. Where will a careless solver go wrong, and why is that a fair trap?
3. How can a program see that the result is right?

No good answer to line 3? Choose another idea.

### 2. Make the folder and write the instruction

```sh
harbor init yourname/task-name --task
```

Write `instruction.md` in the words of a colleague who needs the work done. It must say the goal, each rule that the tests check, the full path of the result, and its exact shape. It must not say how to solve it, and must not name the traps.

Test it: could a stranger who sees only this text and the box know what "done" means?

### 3. Build the box

`environment/` holds what the agent may see, and nothing else. No solution, no tests, no expected numbers. Give exact versions for each package.

Look around in it yourself:

```sh
harbor task start-env -p task-name -e docker -a -i
```

### 4. Write the tests

Read `references/tests.md` before this step. The short form:

- Leave the test in its own box, which is the default. List each file that it needs under `artifacts` at the top of `task.toml`.
- Each rule in the instruction has a test, and each test has a rule in the instruction.
- Look at the result, not at the way that the agent took.
- **The test file that `harbor init` makes always passes.** Replace it, or an agent that does nothing gets full points.

### 5. Solve it yourself

`solution/solve.sh` must do the work and not only print the answer. If there is a second honest way, add it too. Tests that accept only your way are too narrow.

### 6. Prove it

Write three to six wrong solutions into `wrong/`. Each is a small script with one mistake that a real solver could make. Then run, with the full path to this skill's folder:

```sh
python scripts/prove.py path/to/task-name
```

It copies the task and runs the real Harbor again and again:

| Run | Must get |
|---|---|
| `harbor lint` | No findings |
| Your solution, and each other solution | 1 |
| An agent that does nothing | 0 |
| Each wrong solution | 0 |

It needs Docker and Harbor, but no AI key. Repair the task until every line says ok. If a wrong solution gets 1, repair the test. Never remove the wrong solution to make the list green.

### 7. Let a real agent try, and read what it did

This costs money, so ask first.

```sh
harbor run -p task-name -a claude-code -m anthropic/claude-haiku-4-5 -k 3
harbor view jobs
```

Read the steps of each failed try, and decide whose fault it was:

- **The agent's:** it broke a rule that it could read. The task is good.
- **Yours:** the rule was missing, the box was broken, or a right answer was refused. Repair the task and go back to step 6.

If every try passes, the task may be too easy. Make the thinking harder, not the format. If you only changed the tests, `harbor job regrade` scores the old tries again without paying for new ones.

## Files here

- `references/approach.md`: how to think about a task, and where ideas come from
- `references/tests.md`: tests, the ways to cheat, and how to close them
- `references/commands.md`: every useful command, when to use it, and what costs money
- `references/more.md`: several steps, more boxes, partial points, network rules, publishing
- `assets/cafe-hours/`: a complete small task with two solutions and six wrong ones. Read it with the person when they want to see how the parts fit.
- `scripts/prove.py`: step 6

Harbor's makers have their own skills, which go deeper into settings and scoring: `npx skills add harbor-framework/harbor --skill create-task` and `--skill rewardkit`. They fit well beside this one.
