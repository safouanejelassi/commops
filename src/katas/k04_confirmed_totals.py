from dataclasses import dataclass, field
from decimal import Decimal
from uuid import uuid4


@dataclass(frozen=True)
class Line:
    sku: str
    prix_unitaire: Decimal
    quantity: int


@dataclass(frozen=True)
class Order:
    status: str
    lines: tuple[
        Line, ...
    ]  # I use a tuple to ensure immutability because with lists, you can modify the contents of the list even if the dataclass is frozen using appends for example.
    adresse: str
    id: str = field(default_factory=lambda: str(uuid4()))

    @property
    def total(self) -> Decimal:
        # we use sum instead of reduce because sum is more efficient and readable for this use case. It also avoids the need to import reduce from functools, which can be less intuitive for some readers.
        return sum(
            (line.prix_unitaire * line.quantity for line in self.lines),
            start=Decimal("0.00"),
        )  # I use a generator expression here to calculate the total price of the order by multiplying the unit price by the quantity for each line item and summing them up. This is more efficient than creating a list of all the line totals first and then summing them, as it avoids creating an intermediate list in memory.


def confirmed_totals(orders: list[Order]) -> list[tuple[str, Decimal]]:
    """this function takes a list of orders and returns a list of tuples with the order id and total price, but only for orders that are confirmed."""

    totals = [
        (order.id, order.total) for order in orders if order.status == "confirmed"
    ]  # I use a list comprehension here to create a list of tuples containing the order id and total for each order that is confirmed. This is more efficient than using a map and filter combination, as it avoids creating an intermediate list of all orders and then filtering them, and instead creates the final list in one pass.
    return totals
