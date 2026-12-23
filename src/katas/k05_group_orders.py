from collections import Counter, defaultdict

from katas.k04_confirmed_totals import Order


def count_by_status(orders: list[Order]) -> dict[str, int]:
    """Count the number of orders by status.
    Args:
        orders: List of Order objects.
    Returns:
        Dictionary with order status as keys and counts as values."""
    return dict(Counter(order.status for order in orders))


def group_by_governorate(orders: list[Order]) -> dict[str, list[Order]]:
    """Group orders by governorate.
    Args:
        orders: List of Order objects.
    Returns:
        Dictionary with governorate as keys and lists of Order objects as values.
        If an order has no governorate, it will be grouped under the key "inconnu"."""
    grouped_orders: defaultdict[str, list[Order]] = defaultdict(list)
    for order in orders:
        key: str = order.governorate if order.governorate is not None else "inconnu"
        grouped_orders[key].append(order)
    return dict(grouped_orders)
