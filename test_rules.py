import pytest

from rules import can_create, order_status

# can_create(people, total_sar) -> True or False
LIMIT_CASES = [
    (2, 100, True),  # TC1: minimum allowed people and minimum order
    (7, 100, False),  # TC2: one above the maximum people limit
]

# order_status(total_sar) -> "ready" or "on_hold"
SPECIAL_CASES = [
    (99, "on_hold"),  # TC3: just below the minimum order
    (100, "ready"),  # TC4: exactly at the minimum order
]


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    result = can_create(people, total_sar)
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    result = order_status(total_sar)
    assert result == expected
