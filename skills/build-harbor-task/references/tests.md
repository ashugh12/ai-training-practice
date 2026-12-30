# Tests that are fair and hard to cheat

## Two boxes

New tasks run the tests in a second, fresh box. The agent never sees it. Only the files under `artifacts` go there, to the same path that they had before:

```toml
artifacts = ["/app/paid_minutes.json"]   # at the top, before any [section]

[verifier]
environment_mode = "separate"
```

Common trap: a test cannot find a file, because nobody listed it as an artifact.

With this setup, `tests/Dockerfile` installs what the tests need and copies them in. Do not install or download anything in `test.sh`. If the internet is slow that day, a good answer would fail.

If the tests need something that is still running, such as a server, one shared box is possible with `environment_mode = "shared"`. Then the agent and the tests live together, so be more careful.

## The reward

`test.sh` writes one number to `/logs/verifier/reward.txt`, or several named numbers to `reward.json`. If both exist, Harbor takes `reward.json`. Write a reward in every case, also when a test fails.

## Match them, line by line

Make two lists: the rules in the instruction, and the tests. Draw the lines between them.

- A rule without a test: a wrong answer can pass.
- A test without a rule: a right answer can fail. This is the unfair one.

## Three ways to cheat

Harbor's makers name three kinds. Go through them for each task.

| Kind | What happens | What helps |
|---|---|---|
| Tampering | The agent changes the test or writes its own reward | A second box |
| Cheating | It finds the answer in the box or online | Look at every file in `environment/`, use made-up data, limit the network |
| Loophole | It passes the tests without doing the work | Wrong solutions in `wrong/`, and more than one case |

Loopholes are the most common, and only your own imagination finds them. Ask: "If I wanted the point and did not care about the work, what would I write?"

## Small rules

- Compare numbers as numbers. Accept a small difference if the instruction allows rounding.
- Do not search the agent's code for a word. Look at what it made.
- An empty result, a missing file and broken JSON must all get 0, with a clear message.
- Each edge case needs a line in the data. A rule about "more than six hours" needs somebody who worked exactly six.
- Tests must give the same result each time. No clock, no chance, no live website.

## If the result is a program

Then the tests must run code that the agent wrote, and that code can attack the test. Prefer a task whose result is a data file. If you cannot, use the safe worker from Reward Kit: https://github.com/harbor-framework/harbor/tree/main/examples/tasks/secure-python-worker

## Read more

- Stopping cheats, from the makers of Harbor: https://www.harborframework.com/docs/news/reward-hacking
- The second box: https://www.harborframework.com/docs/tasks/separate-verifier
