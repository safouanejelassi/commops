import pytest

from katas.k04_confirmed_totals import Order
from katas.k05_group_orders import count_by_status, group_by_governorate

order1 = Order(
    id="order1",
    status="confirmed",
    lines=(),
    raw_address="123 Main St",
    gouvernorate="Tunis",
)
order2 = Order(
    id="order2",
    status="pending",
    lines=(),
    raw_address="456 Elm St",
    gouvernorate="Sfax",
)
order3 = Order(
    id="order3",
    status="confirmed",
    lines=(),
    raw_address="789 Oak St",
    gouvernorate="Tunis",
)
order4 = Order(
    id="order4",
    status="shipped",
    lines=(),
    raw_address="101 Pine St",
    gouvernorate="Sousse",
)


def test_count_by_status_returns_empty_dict_when_no_orders() -> None:
    orders: list[Order] = []
    result = count_by_status(orders)
    assert result == {}


def test_count_by_status_returns_correct_counts_for_mixed_statuses() -> None:
    orders = [order1, order2, order3, order4]
    result = count_by_status(orders)
    assert result == {"confirmed": 2, "pending": 1, "shipped": 1}


def test_group_by_governorate_returns_empty_dict_when_no_orders() -> None:
    orders: list[Order] = []
    result = group_by_governorate(orders)
    assert result == {}


def test_group_by_governorate_returns_one_group_when_all_orders_have_same_governorate() -> (
    None
):
    orders = [order1, order3]
    result = group_by_governorate(orders)
    assert result == {"Tunis": [order1, order3]}


def test_group_by_governorate_returns_inconnu_for_orders_with_no_governorate() -> None:
    order_no_gov = Order(
        id="order5",
        status="confirmed",
        lines=(),
        raw_address="202 Maple St",
    )
    orders = [order_no_gov]
    result = group_by_governorate(orders)
    assert result == {"inconnu": [order_no_gov]}


def test_group_by_gouvernate_keeps_orders_ordered() -> None:
    orders = [order1, order2, order3, order4]
    result = group_by_governorate(orders)
    assert result == {
        "Tunis": [order1, order3],
        "Sfax": [order2],
        "Sousse": [order4],
    }


def test_group_by_governorate_raises_key_error_for_nonexistent_governorate() -> None:
    orders = [order1, order2, order3, order4]
    result = group_by_governorate(orders)
    with pytest.raises(KeyError):
        _ = result["NonexistentGovernorate"]
