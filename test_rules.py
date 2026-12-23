import pytest

from rules import can_create, order_status, person_share

# can_create(people, total_sar) -> True or False
LIMIT_CASES = [
    (1, 100, False),  # Below minimum group size
    (2, 100, True),   # Minimum allowed group size
    (6, 100, True),   # Maximum allowed group size
    (7, 100, False),  # Above maximum group size
]

# order_status(total_sar) -> "ready" or "on_hold"
SPECIAL_CASES = [
    (99, "on_hold"),  # Just below the minimum order
    (100, "ready"),   # Exactly at the minimum order
]


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    result = can_create(people, total_sar)
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    result = order_status(total_sar)
    assert result == expected


@pytest.mark.parametrize("people", [0, -1])
def test_person_share_rejects_non_positive_group_size(people: int) -> None:
    with pytest.raises(ValueError, match="people must be greater than zero"):
        person_share(50, 10, people)


def test_person_share_divides_delivery_equally() -> None:
    assert person_share(50, 12, 3) == 54
