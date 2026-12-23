from decimal import Decimal

from katas.k04_confirmed_totals import Line, Order, confirmed_totals


def test_confirmed_totals_returns_empty_list_when_no_orders() -> None:
    orders: list[Order] = []
    result = confirmed_totals(orders)
    assert result == []


def test_confirmed_totals_returns_decimal_totals_for_confirmed_orders_with_no_lines() -> (
    None
):
    order = Order(
        id="order1",
        status="confirmed",
        lines=(),
        raw_address="123 Main St",
    )
    orders = [order]
    result = confirmed_totals(orders)
    assert result == [(order.id, Decimal("0.00"))]
    assert type(result[0][1]) is Decimal


def test_confirmed_totals_returns_empty_list_when_no_confirmed_orders() -> None:
    order = Order(
        id="order1",
        status="pending",
        lines=(Line(sku="A", unit_price=Decimal("10.00"), quantity=2),),
        raw_address="123 Main St",
    )
    orders = [order]
    result = confirmed_totals(orders)
    assert result == []


def test_confirmed_totals_includes_only_confirmed_orders() -> None:
    order1 = Order(
        id="order1",
        status="confirmed",
        lines=(Line(sku="A", unit_price=Decimal("10.00"), quantity=2),),
        raw_address="123 Main St",
    )
    order2 = Order(
        id="order2",
        status="pending",
        lines=(Line(sku="B", unit_price=Decimal("20.00"), quantity=1),),
        raw_address="456 Elm St",
    )
    order3 = Order(
        id="order3",
        status="confirmed",
        lines=(Line(sku="C", unit_price=Decimal("15.00"), quantity=3),),
        raw_address="789 Oak St",
    )

    orders = [order1, order2, order3]
    result = confirmed_totals(orders)

    assert result == [
        ("order1", Decimal("20.00")),
        ("order3", Decimal("45.00")),
    ]
