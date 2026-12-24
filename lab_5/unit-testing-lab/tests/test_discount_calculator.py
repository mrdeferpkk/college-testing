import pytest

from app.discount_calculator import DiscountCalculator


@pytest.fixture
def calculator():
    return DiscountCalculator()


@pytest.mark.parametrize("amount,expected", [
    (0, 0),
    (999, 0),
    (1000, 5),
    (1999, 5),
    (2000, 10),
    (4999, 10),
    (5000, 15),
])
def test_base_discount(calculator, amount, expected):
    assert calculator.base_discount(amount) == expected


@pytest.mark.parametrize("amount", [-1, 1.5, True])
def test_invalid_base_discount(calculator, amount):
    with pytest.raises(ValueError):
        calculator.base_discount(amount)


@pytest.mark.parametrize("loyal,expected", [(True, 10), (False, 0)])
def test_loyalty_discount(calculator, loyal, expected):
    assert calculator.loyalty_discount(loyal) == expected


def test_invalid_loyalty_flag(calculator):
    with pytest.raises(ValueError):
        calculator.loyalty_discount(1)


@pytest.mark.parametrize("amount,loyal,expected", [
    (1000, True, 15),
    (5000, True, 20),
    (2000, True, 20),
])
def test_total_discount(calculator, amount, loyal, expected):
    assert calculator.total_discount(amount, loyal) == expected


@pytest.mark.parametrize("amount,loyal,expected", [
    (1000, False, 950),
    (5000, True, 4000),
    (0, False, 0),
])
def test_final_price(calculator, amount, loyal, expected):
    assert calculator.final_price(amount, loyal) == expected


@pytest.mark.parametrize("amount,loyal", [(-1, False), (1000, "yes")])
def test_invalid_final_price(calculator, amount, loyal):
    with pytest.raises(ValueError):
        calculator.final_price(amount, loyal)
