# Fix an issue in a repository

**The job:** this is the shape of SWE-bench. There is a repository, an issue that somebody wrote, and hidden tests. Paid work asks you to write such tasks, to solve them, or to check them.

**Time:** 30 minutes

## The issue

> **The shares do not add up**
>
> Three of us paid a bill of 10.00. `split_bill(1000, 3)` gives `[333, 333, 333]`, and that is 9.99. Somebody has to pay the last cent. We do not mind who, but the shares must add up to the total, and nobody should pay more than one cent more than anybody else.
>
> If there are cents left, please give them to the first people in the list, so that the result is always the same.

## Do this

1. Read `start/splitter/core.py`. See the problem with your own eyes first.
2. Write a test that shows the problem in `start/tests/test_issue.py`. It must **fail** on the old code.
3. Repair the code. Change as little as you can.
4. Run the check. It uses hidden tests, in two groups:
   - **FAIL_TO_PASS:** these failed before and must pass now. The issue is solved.
   - **PASS_TO_PASS:** these passed before and must still pass. You broke nothing.

Your test file can begin like this:

```python
import unittest

from splitter import split_bill


class Issue(unittest.TestCase):
    def test_shares_add_up(self):
        ...
```

## Watch out

- Do not look into `key/` first. In a real project, that would be cheating.
- A test that passes on the old code proves nothing.

## Learn more

- [How SWE-bench was built, Stanford, 82 min](https://www.youtube.com/watch?v=heiGKFgvJvk)
- [All lessons](../../docs/LESSONS.md)
