from decimal import Decimal

import pytest

from katas.k03_resolve_cod_amount import resolve_cod_amount


def test_resolve_cod_amount_rejects_negative_override() -> None:
    with pytest.raises(ValueError, match="Override amount cannot be negative."):
        resolve_cod_amount(Decimal("-1"), Decimal("100"))


def test_resolve_cod_amount_rejects_override_greater_than_order_total() -> None:
    with pytest.raises(
        ValueError, match="Override amount cannot be greater than the order total."
    ):
        resolve_cod_amount(Decimal("150"), Decimal("100"))


def test_resolve_cod_amount_returns_zero_when_override_is_zero() -> None:
    assert resolve_cod_amount(Decimal("0"), Decimal("100")) == Decimal("0")


def test_resolve_cod_amount_returns_order_total_when_override_is_none() -> None:
    assert resolve_cod_amount(None, Decimal("100")) == Decimal("100")


def test_resolve_cod_amount_returns_override_when_override_is_valid() -> None:
    assert resolve_cod_amount(Decimal("50"), Decimal("100")) == Decimal("50")


def test_resolve_cod_amount_returns_override_when_equal_to_order_total() -> None:
    assert resolve_cod_amount(Decimal("100"), Decimal("100")) == Decimal("100")


def test_float_addition_is_not_exact_for_money() -> None:
    assert 0.1 + 0.2 != 0.3


def test_decimal_addition_is_exact_for_money() -> None:
    assert Decimal("0.1") + Decimal("0.2") == Decimal("0.3")
