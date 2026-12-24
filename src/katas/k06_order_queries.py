from katas.k04_confirmed_totals import Order


def find_order(orders: list[Order], order_id: str) -> Order | None:
    """Find an order by its ID.
    Args:
        orders: List of Order objects.
        order_id: String of the ID of the order to find.
    Returns:
        The Order object with the matching ID, or None if not found."""
    return next((order for order in orders if order.id == order_id), None)


def has_pending_call(orders: list[Order]) -> bool:
    """Check if any order needs to be called
    Args:
        orders: List of Order objects.
    Returns:
        true if any order's status is on_hold or to_call, false if not"""
    return any(order.status in ("on_hold", "to_call") for order in orders)


def all_confirmed(orders: list[Order]) -> bool:
    """ " check if all orders has 'confirmed' status
    Args:
        orders: List of Order objects.
    Returns:
        true if all orders are confirmed, false if not."""
    return all(order.status == "confirmed" for order in orders)


def first_line_sku(order: Order | None) -> str | None:
    """ "returns the SKU of the first line
    Args:
        order: Order object
    Returns:
        sku of the first line or None if no line is available."""
    if order is None:
        return None
    return next((line.sku for line in order.lines), None)
