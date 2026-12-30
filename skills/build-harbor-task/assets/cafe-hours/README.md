# Café hours

A complete small Harbor task, made up for learning. It is easy on purpose. A real benchmark needs a harder idea.

| Part | Look at |
|---|---|
| `instruction.md` | Three rules, the path and the shape. No hint about the traps |
| `environment/shifts.csv` | One row for each trap: exactly six hours, six hours and one minute, a night, a double row |
| `solution/` | Two honest ways, so the tests cannot depend on one of them |
| `tests/` | Runs in its own box. Each number was worked out by hand |
| `wrong/` | Six mistakes that must get 0. Harbor does not use this folder. `prove.py` does |

```sh
python ../../scripts/prove.py . --solutions 2
```
