"""Each test belongs to one rule in instruction.md."""
import json
from pathlib import Path

import pytest

RESULT = Path("/app/paid_minutes.json")
# Worked out by hand from shifts.csv.
EXPECTED = {
    "Mara": 1180,   # 360 + 460 + 360: the double row counts once, six hours exactly have no break
    "Tobi": 1171,   # 480 + 331 + 180 + 180: six hours and one minute have a break
    "Ines": 1035,   # 360 + 225 + 450: two shifts end on the next day
    "Yusuf": 820,   # 360 + 460: both end on the next day
    "Lena": 165,
}


@pytest.fixture
def result():
    assert RESULT.is_file(), f"{RESULT} is missing"
    data = json.loads(RESULT.read_text())
    assert isinstance(data, dict), "the result must be one JSON object"
    return data


def test_everybody_is_in_it(result):
    assert set(result) == set(EXPECTED)


def test_whole_numbers(result):
    assert all(type(v) is int for v in result.values()), result


@pytest.mark.parametrize("name", EXPECTED)
def test_paid_minutes(result, name):
    assert result.get(name) == EXPECTED[name], f"{name}: expected {EXPECTED[name]}, found {result.get(name)}"
