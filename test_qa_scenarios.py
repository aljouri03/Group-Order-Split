"""Additional QA scenarios for subtotal eligibility and order status."""
import pytest

from rules import can_create, order_status


@pytest.mark.parametrize("people", [2, 4, 6])
def test_creation_below_minimum_subtotal(people):
    assert can_create(people, 99) is False


@pytest.mark.parametrize("people", [2, 4, 6])
def test_creation_above_minimum_subtotal(people):
    assert can_create(people, 101) is True


def test_status_above_minimum_subtotal():
    assert order_status(101) == "ready"
