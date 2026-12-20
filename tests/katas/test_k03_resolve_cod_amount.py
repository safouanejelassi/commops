import pytest

from katas.k03_resolve_cod_amount import resolve_cod_amount


def test_resolve_cod_amount_rejects_negative_override() -> None:
    with pytest.raises(ValueError, match="Override amount cannot be negative."):
        resolve_cod_amount(-1, 100)


def test_resolve_cod_amount_rejects_override_greater_than_order_total() -> None:
    with pytest.raises(
        ValueError, match="Override amount cannot be greater than the order total."
    ):
        resolve_cod_amount(150, 100)


def test_resolve_cod_amount_returns_zero_when_override_is_zero() -> None:
    assert resolve_cod_amount(0, 100) == 0


def test_resolve_cod_amount_returns_order_total_when_override_is_none() -> None:
    assert resolve_cod_amount(None, 100) == 100


def test_resolve_cod_amount_returns_override_when_override_is_valid() -> None:
    assert resolve_cod_amount(50, 100) == 50


def test_resolve_cod_amount_returns_override_when_equal_to_order_total() -> None:
    assert resolve_cod_amount(100, 100) == 100
