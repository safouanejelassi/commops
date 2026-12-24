from decimal import Decimal

import pytest

from katas.k04_confirmed_totals import Line, Order
from katas.k06_order_queries import (
    all_confirmed,
    find_order,
    first_line_sku,
    has_pending_call,
)

shoes_rack_line = Line("sku1", Decimal(25), 2)
landary_rack_line = Line("sku2", Decimal(134), 5)
clothes_rack_line = Line("sku3", Decimal(108), 4)

order_confirmed = Order(
    "order1",
    "confirmed",
    (shoes_rack_line, landary_rack_line, clothes_rack_line),
    "adress for confirmed",
)
second_order_confirmed = Order(
    "order2", "confirmed", (shoes_rack_line, clothes_rack_line), "adress for confirmed"
)
order_on_hold = Order(
    "order3", "on_hold", (shoes_rack_line, clothes_rack_line), "adress for pending"
)
order_to_call = Order(
    "order3", "to_call", (shoes_rack_line, clothes_rack_line), "adress for pending"
)
order_with_no_line = Order("order4", "confirmed", (), "no line for adress")


def test_find_order_returns_none_when_no_order_found() -> None:
    assert find_order([order_confirmed, second_order_confirmed], "order5") is None


def test_has_pending_call_returns_false_when_orders_is_empty() -> None:
    assert has_pending_call([]) is False


def test_all_confirmed_returns_false_when_orders_is_empty() -> None:
    assert all_confirmed([]) is False


def test_first_line_sku_returns_none_when_order_is_none() -> None:
    assert first_line_sku(None) is None


def test_find_order_returns_correct_order() -> None:
    assert (
        find_order([order_confirmed, second_order_confirmed], "order1")
        == order_confirmed
    )


def test_find_order_returns_none_when_order_not_found() -> None:
    assert find_order([order_confirmed, second_order_confirmed], "no_existing") is None


def test_has_pending_call_returns_true_when_orders_has_to_call_status() -> None:
    assert has_pending_call([order_to_call, order_confirmed]) is True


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
