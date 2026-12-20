from katas.k03_resolve_cod_amount import resolve_cod_amount


def test_resolve_cod_amount_dont_accept_negative_override() -> None:
    try:
        resolve_cod_amount(-1, 100)
    except ValueError as e:
        assert str(e) == "Override amount cannot be negative."


def test_resolve_cod_amount_dont_accept_override_greater_than_order_total() -> None:
    try:
        resolve_cod_amount(150, 100)
    except ValueError as e:
        assert str(e) == "Override amount cannot be greater than the order total."


def test_resolve_cod_amount_return_0_when_override_is_0() -> None:
    assert resolve_cod_amount(0, 100) == 0


def test_resolve_cod_amount_return_order_total_when_override_is_none() -> None:
    assert resolve_cod_amount(None, 100) == 100


def test_resolve_cod_amount_return_ovveride_when_override_is_valid() -> None:
    assert resolve_cod_amount(50, 100) == 50


def test_resolve_cod_amount_return_overrided_when_override_is_equal_to_order_total() -> (
    None
):
    assert resolve_cod_amount(100, 100) == 100
