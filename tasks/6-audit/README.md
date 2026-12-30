# Find the broken benchmark task

**The job:** before a task trains or tests a model, somebody checks that the task itself is right. Listings call this benchmark auditing, task quality or grading integrity.

**Time:** 30 minutes

## Do this

There are five small tasks in the folders `task-1` to `task-5`. Each one has an instruction, a solution and tests. **One of them is fine.** For each task, choose one word:

| Word | It means |
|---|---|
| `leak` | The answer lies somewhere that the model can read |
| `weak-test` | A wrong solution passes |
| `hidden-rule` | The tests want something that the instruction never says |
| `flaky` | The same solution sometimes passes and sometimes fails |
| `none` | Nothing is wrong |

Write the word in `answer.json`, with a reason of 8 words or more. Name the file, the line or the value that proves it.

## How to look

1. Read the instruction only. What would **you** build?
2. Read the tests. Would your version pass? Would a lazy, wrong version pass too?
3. Look at everything in `environment/`. The model sees all of it.
4. Ask what changes if you run it a hundred times.

## Learn more

- [What makes a good Terminal-Bench task, to read](https://www.tbench.ai/news/writing-a-good-terminal-bench-task)
- [All lessons](../../docs/LESSONS.md)
