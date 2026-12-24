import pytest

from app.parking_calculator import ParkingCalculator


@pytest.fixture
def calculator():
    return ParkingCalculator()


@pytest.mark.parametrize("tariff,expected", [
    ("standard", 30),
    ("premium", 50),
])
def test_hourly_rate(calculator, tariff, expected):
    assert calculator.hourly_rate(tariff) == expected


def test_unknown_tariff(calculator):
    with pytest.raises(ValueError):
        calculator.hourly_rate("unknown")


@pytest.mark.parametrize("minutes,expected", [
    (0, 0),
    (15, 0),
    (16, 1),
    (75, 1),
    (76, 2),
])
def test_billable_hours(calculator, minutes, expected):
    assert calculator.billable_hours(minutes) == expected


@pytest.mark.parametrize("minutes", [-1, 1.5, True])
def test_invalid_billable_hours(calculator, minutes):
    with pytest.raises(ValueError):
        calculator.billable_hours(minutes)


@pytest.mark.parametrize("minutes,tariff,expected", [
    (16, "standard", 30),
    (16, "premium", 50),
    (1440, "premium", 200),
])
def test_daily_price(calculator, minutes, tariff, expected):
    assert calculator.daily_price(minutes, tariff) == expected


@pytest.mark.parametrize("minutes", [1441, -1, 1.5, True])
def test_invalid_daily_duration(calculator, minutes):
    with pytest.raises(ValueError):
        calculator.daily_price(minutes)


def test_unknown_tariff_in_daily_price(calculator):
    with pytest.raises(ValueError):
        calculator.daily_price(0, "unknown")


@pytest.mark.parametrize("minutes,expected", [
    (0, 0),
    (15, 0),
    (16, 30),
    (75, 30),
    (76, 60),
])
def test_calculate_standard(calculator, minutes, expected):
    assert calculator.calculate(minutes, "standard") == expected


@pytest.mark.parametrize("minutes,expected", [
    (1440, 200),
    (1455, 200),
    (1456, 230),
    (2880, 400),
])
def test_calculate_multiple_days(calculator, minutes, expected):
    assert calculator.calculate(minutes) == expected


@pytest.mark.parametrize("minutes,tariff", [
    (-1, "standard"),
    (1.5, "standard"),
    (0, "unknown"),
])
def test_invalid_calculate(calculator, minutes, tariff):
    with pytest.raises(ValueError):
        calculator.calculate(minutes, tariff)
