import pytest

from shop.cart import ShoppingCart
from shop.product import Product


@pytest.fixture
def keyboard():
    return Product("Keyboard", 1000)


@pytest.fixture
def mouse():
    return Product("Mouse", 500)


def test_new_cart_is_empty(keyboard):
    cart = ShoppingCart()
    assert cart.is_empty()
    assert cart.get_items() == {}
    assert cart.get_total() == 0


def test_add_one_product(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard, 2)
    assert cart.get_items()[keyboard] == 2
    assert cart.get_item_count() == 2


def test_add_two_different_products(keyboard, mouse):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.add_product(mouse)
    assert len(cart.get_items()) == 2


def test_readding_product_increases_quantity(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.add_product(keyboard, 2)
    assert cart.get_items()[keyboard] == 3


def test_get_total(keyboard, mouse):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.add_product(mouse)
    assert cart.get_total() == 5000


def test_quantity_greater_than_one_is_calculated(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard, 3)
    assert cart.get_total() == 3000


def test_remove_product(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.remove_product(keyboard)
    assert cart.is_empty()


def test_remove_product_partially(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard, 3)
    cart.remove_product(keyboard, 1)
    assert cart.get_items()[keyboard] == 2


def test_partial_removal_of_last_unit_removes_product(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.remove_product(keyboard, 1)
    assert cart.is_empty()


def test_remove_more_than_in_cart_raises_error(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard, 2)
    with pytest.raises(ValueError):
        cart.remove_product(keyboard, 3)


def test_remove_unknown_product_raises_error(keyboard):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        cart.remove_product(keyboard)


@pytest.mark.parametrize("quantity", [0, -1, 1.5, "1", True])
def test_invalid_quantity_raises_error(keyboard, quantity):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        cart.add_product(keyboard, quantity)


def test_remove_invalid_quantity_raises_error(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard, 2)
    with pytest.raises(ValueError):
        cart.remove_product(keyboard, 0)


def test_coupon_discounts_total(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.set_coupon(10)
    assert cart.get_total() == 900


@pytest.mark.parametrize("percent", [-1, 21, "10", None])
def test_invalid_coupon_raises_error(percent):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        cart.set_coupon(percent)


def test_product_discount_is_used(keyboard):
    keyboard.set_discount(10)
    cart = ShoppingCart()
    cart.add_product(keyboard, 2)
    assert cart.get_total() == 1800


def test_product_discount_and_coupon_are_combined(keyboard):
    keyboard.set_discount(10)
    cart = ShoppingCart()
    cart.add_product(keyboard, 2)
    cart.set_coupon(10)
    assert cart.get_total() == 1620


def test_clear_empties_cart_and_coupon(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.set_coupon(10)
    cart.clear()
    assert cart.is_empty()
    assert cart.get_item_count() == 0
    assert cart.get_total() == 0


def test_clear_coupon_does_not_affect_future_items(keyboard, mouse):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    cart.set_coupon(10)
    cart.clear()
    cart.add_product(mouse)
    assert cart.get_total() == 500


def test_get_items_returns_copy(keyboard):
    cart = ShoppingCart()
    cart.add_product(keyboard)
    items = cart.get_items()
    items[keyboard] = 99
    assert cart.get_items()[keyboard] == 1
