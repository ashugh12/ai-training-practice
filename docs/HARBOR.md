# Your first Harbor task

[Harbor](https://www.harborframework.com/docs) is a free, open tool. It puts an AI agent in a closed box, gives it a job, and scores what it leaves behind. Here is how to go at it, from nothing to a task that holds.

## Let your AI teach you, or build with you

This repo has a skill for Claude, Codex, Cursor and other AI apps:

```sh
npx skills add ashugh12/ai-training-practice --skill build-harbor-task
```

Then say one of these:

- "Teach me Harbor. I want to build my first task, one step at a time."
- "Help me turn something from my work into a Harbor task."
- "Can an agent cheat in this task? Look at the folder and prove it."

**Not for paid projects that forbid AI.** Many do. Read their rules first, and never give an AI their material.

## Or do it by hand

You need Docker, Python and one free evening.

1. **Read a whole task first.** Open [cafe-hours](../skills/build-harbor-task/assets/cafe-hours). Read the instruction, solve it in your head, then read the tests.
2. **Repair one.** Do [practice task 7](../tasks/7-harbor). It has four faults.
3. **Find your own idea.** Something that took you an afternoon and can be checked in a minute. [How to choose](../skills/build-harbor-task/references/approach.md)
4. **Make the folder.** `pip install harbor`, then `harbor init yourname/task-name --task`.
5. **Write the instruction, then the box, then the tests.** Each rule needs a test, and each test needs a rule. [How to write tests](../skills/build-harbor-task/references/tests.md)
6. **Prove it.** Your solution gets 1. Doing nothing gets 0. Wrong solutions get 0. One command runs it all:

   ```sh
   python skills/build-harbor-task/scripts/prove.py path/to/task-name
   ```

7. **Let a real agent try.** This costs money. Read what it did, and ask: was it the agent's fault, or yours?

A new Harbor task has a test that always passes. If you forget to replace it, an agent that does nothing gets full points. Step 6 finds that.

[All commands, and which cost money](../skills/build-harbor-task/references/commands.md), and [lessons to watch](LESSONS.md)
