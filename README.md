# AI training practice

AI companies pay people to compare answers, write rubrics, mark pictures, build tests and check each other's work. **Here you can practise that work before you apply.** Nine small tasks. A program scores each one on your computer.

Free and open source. No login, nothing to install except Python 3.11 or newer.

```sh
git clone https://github.com/ashugh12/ai-training-practice
cd ai-training-practice
python practise.py            # see the tasks
python practise.py start 1    # begin the first one
python practise.py check 1    # get your score
```

On some computers the command is `python3`.

## The tasks

| | Task | You learn | You need |
|---|---|---|---|
| 1 | [Choose the better of two answers](tasks/1-compare) | Compare and give a reason with proof | Nothing |
| 2 | [Write a rubric](tasks/2-rubric) | Lines that two strangers score the same way | Nothing |
| 3 | [Draw boxes in a picture](tasks/3-image) | Image annotation, IoU | A browser |
| 4 | [Mark events in a clip](tasks/4-video) | Video annotation, exact times | A browser |
| 5 | [Fix an issue in a repository](tasks/5-fix-a-repo) | The shape of SWE-bench | Some Python |
| 6 | [Find the broken benchmark task](tasks/6-audit) | Leaks, weak tests, hidden rules | Reading Python |
| 7 | [Repair a Harbor task](tasks/7-harbor) | Tasks for AI agents, with a reward | Some shell and Python |
| 8 | [Check an AI that talks about trades](tasks/8-trading) | Exact sums, then and now kept apart | A spreadsheet |
| 9 | [Make one task from your own field](tasks/9-your-field) | A sample for your portfolio | Your knowledge |

Not a programmer? Do 1, 2, 3, 4 and 9.

## Build your own Harbor task

[Your first Harbor task](docs/HARBOR.md) shows the way in seven steps. Or let your AI app teach you and build with you:

```sh
npx skills add ashugh12/ai-training-practice --skill build-harbor-task
```

It comes with a [complete example](skills/build-harbor-task/assets/cafe-hours) and a program that proves if your task holds.

## Read these too

- [Lessons to watch](docs/LESSONS.md), one or more for tasks 1 to 7, from Stanford, CVAT, Hugging Face and others
- [What the job listings ask for](docs/JOBS.md), read on Mercor, micro1, Handshake AI and Begun
- [The tools, and which are free](docs/TOOLS.md)
- [Work safely](docs/SAFETY.md): the rules that cost people their account, and how to spot a scam

The full map with lessons, keywords and open jobs is on [thefreeskills.com](https://thefreeskills.com/picks/ai-training/).

## Good to know

- A good score here does not promise a job. Platforms choose people by their own rules, and work can stop at any time.
- All tasks, pictures and numbers are made up for this repository. Nothing comes from a paid project.
- This project is not connected to any company that is named here.

## Add a task

Ideas are welcome, above all from fields such as law, nursing, languages or electronics. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. The most important rule: **never add anything from a paid project.**

[MIT licence](LICENSE)
