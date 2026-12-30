# The tools

You can learn all of this work with free tools.

| For | Tool | Free? | Begin here |
|---|---|---|---|
| Boxes, shapes and video | CVAT | Open source, and a free plan online | [Docs](https://docs.cvat.ai/) |
| Text, pictures, sound, comparing answers | Label Studio | Open source | [Guide](https://labelstud.io/guide/) and the [template for comparing two answers](https://labelstud.io/templates/generative-pairwise-human-preference) |
| Tasks for AI agents | Harbor | Open source | [First task, step by step](https://www.harborframework.com/docs/tasks/task-tutorial) |
| Repository tasks | SWE-bench | Open source. It wants about 120 GB of free space | [How it scores](https://www.swebench.com/SWE-bench/guides/evaluation/) |
| The box that a task runs in | Docker | Free for personal use | [Get started](https://docs.docker.com/get-started/) |
| Tests in Python | pytest | Open source | [Get started](https://docs.pytest.org/en/stable/getting-started.html) |
| Rubrics | Any text file | Yes | [How experts wrote them for PRBench, part 3.2](https://arxiv.org/pdf/2511.11562) |
| Sums and tables | LibreOffice Calc or Google Sheets | Yes | [Calc guide](https://documentation.libreoffice.org/en/english-documentation/) |

## Words you will meet

- **Oracle and nop:** two test runs. The reference solution must get full points, and doing nothing must get none.
- **FAIL_TO_PASS and PASS_TO_PASS:** tests that show the fix works, and tests that show nothing else broke.
- **IoU:** how much two boxes overlap, from 0 to 1.
- **Agreement:** how often two people give the same label. If it is low, the rules are unclear.
