from decimal import Decimal


def resolve_cod_amount(override: Decimal | None, order_total: Decimal) -> Decimal:
    """Return the amount the courier must collect on delivery.

    Args:
        override: Amount entered manually, or None if nothing was entered.
            Zero is valid and means the order was already paid.
        order_total: Total amount of the order.

    Returns:
        The override if one was entered, otherwise the order total.

    Raises:
        ValueError: If the override is negative or greater than the order total.
    """
    if override is None:
        return order_total

    if override < 0:
        raise ValueError("Override amount cannot be negative.")
    if override > order_total:
        raise ValueError("Override amount cannot be greater than the order total.")

    return override
