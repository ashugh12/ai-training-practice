# How to approach a task

## The picture to keep in mind

```
instruction.md  ->  the agent reads it
environment/    ->  the box where the agent works
                    the agent leaves files behind
artifacts       ->  only these files go on to the second box
tests/          ->  the second box looks at them and writes a number
solution/       ->  your proof that it is possible
```

One try of one agent is a **trial**. Many trials are a **job**. The number is the **reward**, usually 1 or 0.

## Where ideas come from

Good: something that took you an afternoon and that you could check in a minute. Ask the person:

- What did you repair last month that looked simple at first?
- Which mistake does every new colleague make?
- What do you check by hand because the tool gets it wrong?

Turn it into something small and made up. No real names, no customer data, no company code.

## Good hard and bad hard

| Good hard | Bad hard |
|---|---|
| Two rules meet in one case | A riddle |
| The first idea works on most of the data, not on all | A strange output format |
| You must look at the data before you write code | A hidden rule that nobody could know |
| The mistake is quiet, and a careful person finds it | A slow download, or too little time |

## Say it short

Two paragraphs are often enough. Each extra sentence can bring a new doubt, or a rule that the tests forget. Write absolute paths. Show the shape of the result with an example that is not the answer.

## Before you go on

- Could a skilled person do it with only the box and the text?
- Is there one right result, or a clear way to accept several?
- Will it still work in a year? A task that reads a live website will not.
- Can the answer be found online by searching? Then change it.

## Read more

- What makes a good task, by a reviewer of Terminal-Bench: https://www.tbench.ai/news/writing-a-good-terminal-bench-task
- The makers of Harbor on tasks and verifiers, Stanford, 73 minutes: https://www.youtube.com/watch?v=7GW-9ug2nvw
- The parts of a task, Harbor: https://docs.harborframework.com/tasks/overview
