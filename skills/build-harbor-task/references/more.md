# When one box and one number are not enough

Begin with the simple form. Take one of these only when the task needs it, and read its page first, because details change.

| You need | Harbor has | Page |
|---|---|---|
| Work in phases, each with its own score | Steps: `harbor init name/task --task --steps 3` | https://www.harborframework.com/docs/tasks/multi-step |
| A database or a server next to the agent | More boxes: `environment/docker-compose.yaml`. The agent's box is always called `main` | https://www.harborframework.com/docs/tasks/multi-container |
| Partial points, or an AI that judges text | Reward Kit | https://www.harborframework.com/docs/rewardkit/quick-start |
| No internet, or only some sites | `network_mode` in `task.toml`: `public`, `no-network` or `allowlist` | https://www.harborframework.com/docs/tasks/network-policies |
| More memory, or a graphics card | `memory_mb`, `cpus`, `gpus` under `[environment]` | https://www.harborframework.com/docs/tasks/resources |
| Many tasks together | A dataset: `harbor init name/set --dataset` | https://www.harborframework.com/docs/datasets/create-a-dataset |

## Three warnings

- **An AI as judge** makes mistakes, and it costs money on each run. Use a program for all that a program can see. Before you trust a judge, let it score ten answers that you scored yourself.
- **Partial points** can reward half a job. Ask what an agent gets that does only the easy part.
- **No internet** also stops a solver from installing packages. Put what it needs into the box, or say so in the instruction.

## Share it

Terminal-Bench takes tasks from everybody, after review. Read its rules first: https://github.com/harbor-framework/terminal-bench/blob/main/CONTRIBUTING.md

A public task can end up in training data. Harbor can add a marker that asks people to leave it out: `harbor init name/task --task --include-canary-strings`.
