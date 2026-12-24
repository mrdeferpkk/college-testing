import pytest

from app.temperature_converter import TemperatureConverter


@pytest.fixture
def converter():
    return TemperatureConverter()


@pytest.mark.parametrize("celsius,expected", [(0, 32), (-273.15, -459.67)])
def test_celsius_to_fahrenheit(converter, celsius, expected):
    assert converter.celsius_to_fahrenheit(celsius) == pytest.approx(expected)


@pytest.mark.parametrize("fahrenheit,expected", [(32, 0), (-459.67, -273.15)])
def test_fahrenheit_to_celsius(converter, fahrenheit, expected):
    assert converter.fahrenheit_to_celsius(fahrenheit) == pytest.approx(expected)


@pytest.mark.parametrize("celsius,expected", [(0, 273.15), (-273.15, 0)])
def test_celsius_to_kelvin(converter, celsius, expected):
    assert converter.celsius_to_kelvin(celsius) == pytest.approx(expected)


@pytest.mark.parametrize("kelvin,expected", [(273.15, 0), (0, -273.15)])
def test_kelvin_to_celsius(converter, kelvin, expected):
    assert converter.kelvin_to_celsius(kelvin) == pytest.approx(expected)


@pytest.mark.parametrize("method,value", [
    ("celsius_to_fahrenheit", -274),
    ("fahrenheit_to_celsius", -460),
    ("celsius_to_kelvin", -274),
    ("kelvin_to_celsius", -1),
])
def test_below_absolute_zero(converter, method, value):
    with pytest.raises(ValueError):
        getattr(converter, method)(value)


@pytest.mark.parametrize("value", ["0", float("nan"), float("inf"), True])
def test_invalid_temperature(converter, value):
    with pytest.raises(ValueError):
        converter.kelvin_to_celsius(value)
