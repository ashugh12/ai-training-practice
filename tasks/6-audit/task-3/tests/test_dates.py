from dates import is_leap


def test_rules():
    assert [is_leap(y) for y in (2024, 2023, 1900, 2000)] == [True, False, False, True]


def test_future():
    assert is_leap(2100) is False
