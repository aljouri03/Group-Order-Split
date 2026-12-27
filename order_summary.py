"""Presentation helpers for group-order information."""


def format_order_summary(people: int, total_sar: int, status: str) -> str:
    """Return a readable one-line summary without changing business rules."""
    return (
        f"Group order: {people} people, "
        f"SAR {total_sar} subtotal, status: {status}."
    )
