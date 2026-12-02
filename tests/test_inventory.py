import pytest

from shop.inventory import Inventory
from shop.product import Product


@pytest.fixture
def keyboard():
    return Product("Keyboard", 1000)


def test_add_new_product(keyboard):
    inventory = Inventory()
    inventory.add_product(keyboard, 5)
    assert inventory.get_quantity(keyboard) == 5


def test_repeated_addition_increases_stock(keyboard):
    inventory = Inventory()
    inventory.add_product(keyboard, 2)
    inventory.add_product(keyboard, 3)
    assert inventory.get_quantity(keyboard) == 5


def test_is_available_true(keyboard):
    inventory = Inventory()
    inventory.add_product(keyboard, 5)
    assert inventory.is_available(keyboard, 3)


def test_is_available_false(keyboard):
    inventory = Inventory()
    inventory.add_product(keyboard, 2)
    assert not inventory.is_available(keyboard, 3)


def test_remove_product_reduces_stock(keyboard):
    inventory = Inventory()
    inventory.add_product(keyboard, 5)
    inventory.remove_product(keyboard, 2)
    assert inventory.get_quantity(keyboard) == 3


def test_remove_more_than_stock_raises_error(keyboard):
    inventory = Inventory()
    inventory.add_product(keyboard, 2)
    with pytest.raises(ValueError):
        inventory.remove_product(keyboard, 3)


def test_unknown_product_quantity_is_zero(keyboard):
    inventory = Inventory()
    assert inventory.get_quantity(keyboard) == 0


@pytest.mark.parametrize("quantity", [0, -1, 1.5, "2", True])
def test_invalid_add_quantity_raises_error(keyboard, quantity):
    inventory = Inventory()
    with pytest.raises(ValueError):
        inventory.add_product(keyboard, quantity)


@pytest.mark.parametrize("quantity", [0, -1, 1.5, "2", True])
def test_invalid_remove_quantity_raises_error(keyboard, quantity):
    inventory = Inventory()
    inventory.add_product(keyboard, 5)
    with pytest.raises(ValueError):
        inventory.remove_product(keyboard, quantity)


def test_custom_low_stock_limit(keyboard):
    inventory = Inventory(low_stock_limit=5)
    inventory.add_product(keyboard, 5)
    assert keyboard in inventory.get_low_stock_products()
    assert inventory.low_stock_limit == 5


@pytest.mark.parametrize("limit", [-1, 1.5, "3", True])
def test_invalid_low_stock_limit_raises_error(limit):
    with pytest.raises(ValueError):
        Inventory(low_stock_limit=limit)


def test_low_stock_products(keyboard):
    mouse = Product("Mouse", 500)
    monitor = Product("Monitor", 10000)
    inventory = Inventory(low_stock_limit=3)
    inventory.add_product(keyboard, 3)
    inventory.add_product(mouse, 2)
    inventory.add_product(monitor, 5)
    low_stock = inventory.get_low_stock_products()
    assert keyboard in low_stock
    assert mouse in low_stock
    assert monitor not in low_stock


def test_remove_last_unit_leaves_zero(keyboard):
    inventory = Inventory()
    inventory.add_product(keyboard, 1)
    inventory.remove_product(keyboard, 1)
    assert inventory.get_quantity(keyboard) == 0
