from decimal import Decimal

from katas.k04_confirmed_totals import Line, Order, confirmed_totals


def test_confirmed_totals_returns_empty_dict_when_no_orders() -> None:
    orders: list[Order] = []
    result = confirmed_totals(orders)
    assert result == []


def test_confirmed_totals_returns_empty_dict_when_no_confirmed_orders() -> None:
    order = Order(
        status="pending",
        lines=(Line(sku="A", prix_unitaire=Decimal("10.00"), quantity=2),),
        adresse="123 Main St",
    )
    orders = [order]
    result = confirmed_totals(orders)
    assert result == []


def test_confirmed_totals_includes_only_confirmed_orders() -> None:
    order1 = Order(
        status="confirmed",
        lines=(Line(sku="A", prix_unitaire=Decimal("10.00"), quantity=2),),
        adresse="123 Main St",
    )
    order2 = Order(
        status="pending",
        lines=(Line(sku="B", prix_unitaire=Decimal("20.00"), quantity=1),),
        adresse="456 Elm St",
    )
    order3 = Order(
        status="confirmed",
        lines=(Line(sku="C", prix_unitaire=Decimal("15.00"), quantity=3),),
        adresse="789 Oak St",
    )

    orders = [order1, order2, order3]
    result = confirmed_totals(orders)

    assert result == [
        (order1.id, Decimal("20.00")),
        (order3.id, Decimal("45.00")),
    ]
