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
    address: str

    @property
    def total(self) -> Decimal:
        # we use sum instead of reduce because its more readable and simple for this case, we dont need to import reduce.
        return sum(
            (line.unit_price * line.quantity for line in self.lines),
            start=Decimal("0.00"),
        )  # I use a generator expression here because no need to create an intermediate list with comprehension


def confirmed_totals(orders: list[Order]) -> list[tuple[str, Decimal]]:
    """Return a list of tuples containing the order ID and total for confirmed orders.
    args:
        orders: List of Order objects.
    returns:
        List of tuples containing the order ID and total for confirmed orders."""

    totals = [
        (order.id, order.total) for order in orders if order.status == "confirmed"
    ]  # I use a list comprehension here because its better than using map and filter, its more readable and simple for this case, we dont need to import map and filter.
    return totals
