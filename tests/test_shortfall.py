import pytest

from sc_opt_template.shortfall import shortfall


def test_shortage_returns_gap() -> None:
    assert shortfall(100, 120) == 20
    assert shortfall(150, 120) == 0
    assert shortfall(0, 50) == 50


def test_negative_supply_check() -> None:
    with pytest.raises(ValueError):
        shortfall(-120, 400)


def test_negative_demand_check() -> None:
    with pytest.raises(ValueError):
        shortfall(0, -100)
