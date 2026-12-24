import pytest

from app.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_new_cart_total(cart):
    assert cart.total() == 0


def test_add_multiple_items(cart):
    cart.add("A", 10, 2)
    cart.add("B", 20)
    assert cart.total() == 40


def test_add_existing_item_increases_quantity(cart):
    cart.add("A", 10, 2)
    cart.add("A", 10)
    assert cart.total() == 30


def test_add_existing_item_with_different_price(cart):
    cart.add("A", 10, 2)
    with pytest.raises(ValueError):
        cart.add("A", 20)
    assert cart.total() == 20


@pytest.mark.parametrize("name,price,quantity", [
    ("", 10, 1),
    ("   ", 10, 1),
    ("A", 0, 1),
    ("A", 10, 0),
    ("A", 10, 1.5),
])
def test_invalid_add(cart, name, price, quantity):
    with pytest.raises(ValueError):
        cart.add(name, price, quantity)
    assert cart.total() == 0


def test_update_quantity(cart):
    cart.add("A", 10, 2)
    cart.update_quantity("A", 1)
    assert cart.total() == 10


def test_update_quantity_invalid(cart):
    cart.add("A", 10, 2)
    with pytest.raises(ValueError):
        cart.update_quantity("A", 0)
    assert cart.total() == 20


def test_update_missing_item(cart):
    with pytest.raises(KeyError):
        cart.update_quantity("B", 1)
    assert cart.total() == 0


def test_remove(cart):
    cart.add("A", 10)
    cart.remove("A")
    assert cart.total() == 0


def test_remove_missing_item(cart):
    with pytest.raises(KeyError):
        cart.remove("B")
    assert cart.total() == 0


def test_clear(cart):
    cart.add("A", 10, 2)
    cart.add("B", 20)
    cart.clear()
    assert cart.total() == 0
