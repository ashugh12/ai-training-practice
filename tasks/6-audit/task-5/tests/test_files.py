import random
import time

from files import newest


def test_newest():
    now = time.time()
    files = {f"f{i}": now - random.randint(0, 3) for i in range(3)}
    files["last"] = now - random.randint(0, 3)
    assert newest(files) == "last"
