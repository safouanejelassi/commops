from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Line:
    sku: str
    unit_price: Decimal
    quantity: int


@dataclass(frozen=True)
class Order:
    id: str
    status: str
    lines: tuple[
        Line, ...
    ]  # I use a tuple to ensure immutability because with lists, you can modify the contents of the list even if the dataclass is frozen using appends for example.
    raw_address: str
    governorate: str | None = None

    @property
    def total(self) -> Decimal:
        return sum(
            (line.unit_price * line.quantity for line in self.lines),
            start=Decimal("0.00"),
        )


def confirmed_totals(orders: list[Order]) -> list[tuple[str, Decimal]]:
    """Return a list of tuples containing the order ID and total for confirmed orders.
    Args:
        orders: List of Order objects.
    Returns:
        List of tuples containing the order ID and total for confirmed orders."""

    totals = [
        (order.id, order.total) for order in orders if order.status == "confirmed"
    ]
    return totals
