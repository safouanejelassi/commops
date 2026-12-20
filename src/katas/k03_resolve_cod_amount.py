from decimal import Decimal


def resolve_cod_amount(override: Decimal | None, order_total: Decimal | None) -> Decimal:
    """
    Resolves the COD amount by returning the override amount, otherwise returning the order total.
    override: The override amount to be used if it is greater than or equal to zero and less than or equal to the order total.
    order_total: The total amount of the order.
    """
    decimal_override: Decimal = (
        Decimal(override) if override is not None else Decimal(0)
    )
    decimal_order_total: Decimal = (
        Decimal(order_total) if order_total is not None else Decimal(0)
    )
    if decimal_override < 0:
        raise ValueError("Override amount cannot be negative.")
    if decimal_override > decimal_order_total:
        raise ValueError("Override amount cannot be greater than the order total.")

    return (
        decimal_override
        if decimal_override >= 0 and override is not None
        else decimal_order_total
    )
