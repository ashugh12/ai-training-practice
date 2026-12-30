# Repair a Harbor task

**The job:** Harbor is an open tool that runs tasks for AI agents in a safe box and scores them. Task authors write the instruction, the box, a solution and the tests.

**Time:** 45 minutes

## The parts

```
start/
  instruction.md        what the agent is asked to do
  task.toml             settings, such as time limits
  environment/          everything the agent can see
  solution/solve.sh     a solution that works, to prove it is possible
  tests/                runs afterwards and writes the reward
```

## Do this

This task has **four faults**. Find them and repair them in `start/`:

1. An agent cannot know where its result must go.
2. The answer lies in the box.
3. The solution does not pass.
4. The tests do not do their job. Think of an agent that does nothing, and of one that writes nonsense.

The word itself may only appear in `app.log` and in `tests/`. Keep the parts of the scripts that read `APP` and `OUT`. They let you test without Docker.

## Run it in the real Harbor

The check above needs only bash. With Docker and Harbor, you can run the real thing:

```sh
pip install harbor
harbor run -p my/7-harbor/start -a oracle    # must get 1
harbor run -p my/7-harbor/start -a nop       # must get 0
```

Guide: <https://www.harborframework.com/docs/tasks/task-tutorial>

## Learn more

- [Using Harbor, Daytona, 18 min](https://www.youtube.com/watch?v=3Hggv3abkmI)
- [Writing tasks and verifiers, Stanford, 73 min](https://www.youtube.com/watch?v=7GW-9ug2nvw)
- [Build your own task next](../../docs/HARBOR.md)
- [All lessons](../../docs/LESSONS.md)
