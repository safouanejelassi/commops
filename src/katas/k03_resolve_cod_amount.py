from decimal import Decimal


def resolve_cod_amount(override: Decimal | None, order_total: Decimal) -> Decimal:
    """
    Resolves the COD amount by returning the override amount, otherwise returning the order total.
    override: The override amount to be used if it is greater than or equal to zero and less than or equal to the order total and is it given.
    order_total: The total amount of the order.
    """
    if override is None:
        return order_total

    if override < 0:
        raise ValueError("Override amount cannot be negative.")
    if override > order_total:
        raise ValueError("Override amount cannot be greater than the order total.")

    return override
