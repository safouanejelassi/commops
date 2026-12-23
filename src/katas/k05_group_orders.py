from collections import Counter, defaultdict

from katas.k04_confirmed_totals import Order


def count_by_status(orders: list[Order]) -> dict[str, int]:
    """Count the number of orders by status.
    args:
        orders: List of Order objects.
    returns:
        Dictionary with order status as keys and counts as values."""
    return dict(Counter(order.status for order in orders))


def group_by_governorate(orders: list[Order]) -> dict[str, list[Order]]:
    """Group orders by governorate.
    args:
        orders: List of Order objects.
    returns:
        Dictionary with governorate as keys and lists of Order objects as values.
    raises:
        key error if we try to access a governorate that does not exist in the orders."""
    grouped_orders: defaultdict[str, list[Order]] = defaultdict(list)
    for order in orders:
        grouped_orders[order.gouvernorate].append(order)
    return dict(grouped_orders)
