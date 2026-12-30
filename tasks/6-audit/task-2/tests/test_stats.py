from stats import median


def test_median_runs():
    assert median([1, 2, 3, 4]) is not None


def test_odd():
    assert median([3, 1, 2]) == 2
