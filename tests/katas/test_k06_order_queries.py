from decimal import Decimal

import pytest

from katas.k04_confirmed_totals import Line, Order
from katas.k06_order_queries import (
    all_confirmed,
    find_order,
    first_line_sku,
    has_pending_call,
)

shoes_rack_line = Line(sku="sku1", unit_price=Decimal(25), quantity=2)
landary_rack_line = Line(sku="sku2", unit_price=Decimal(134), quantity=5)
clothes_rack_line = Line(sku="sku3", unit_price=Decimal(108), quantity=4)

order_confirmed = Order(
    id="order1",
    status="confirmed",
    lines=(shoes_rack_line, landary_rack_line, clothes_rack_line),
    raw_address="adress for confirmed",
)
second_order_confirmed = Order(
    id="order2",
    status="confirmed",
    lines=(shoes_rack_line, clothes_rack_line),
    raw_address="adress for confirmed",
)
order_on_hold = Order(
    id="order3",
    status="on_hold",
    lines=(shoes_rack_line, clothes_rack_line),
    raw_address="adress for pending",
)
order_to_call = Order(
    id="order4",
    status="to_call",
    lines=(shoes_rack_line, clothes_rack_line),
    raw_address="adress for pending",
)
order_with_no_line = Order(
    id="order5", status="confirmed", lines=(), raw_address="no line for adress"
)


def test_find_order_returns_none_when_no_order_found() -> None:
    assert find_order([order_confirmed, second_order_confirmed], "order5") is None


def test_has_pending_call_returns_false_when_orders_is_empty() -> None:
    assert has_pending_call([]) is False


def test_all_confirmed_returns_true_when_orders_is_empty() -> None:
    assert all_confirmed([]) is True


def test_first_line_sku_returns_none_when_order_is_none() -> None:
    assert first_line_sku(None) is None


def test_find_order_returns_correct_order() -> None:
    assert (
        find_order([order_confirmed, second_order_confirmed], "order1")
        == order_confirmed
    )


@pytest.mark.parametrize(
    "order",
    [order_on_hold, order_to_call],
)
def test_has_pending_call_returns_true_when_order_has_pending_status(
    order: Order,
) -> None:
    assert has_pending_call([order]) is True


def test_has_pending_call_returns_false_when_orders_has_no_on_call_or_on_hold_status() -> (
    None
):
    assert has_pending_call([order_confirmed, second_order_confirmed]) is False


def test_all_confirmed_returns_false_when_any_order_is_not_confirmed() -> None:
    assert (
        all_confirmed([order_confirmed, second_order_confirmed, order_on_hold]) is False
    )


def test_all_confirmed_returns_true_when_all_orders_are_confirmed() -> None:
    assert all_confirmed([order_confirmed, second_order_confirmed]) is True


def test_first_line_sku_returns_none_when_order_has_no_lines() -> None:
    assert first_line_sku(order_with_no_line) is None


def test_first_line_sku_returns_sku_of_first_line() -> None:
    assert first_line_sku(order_confirmed) == "sku1"
