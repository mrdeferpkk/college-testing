import pytest

from shop.order_service import OrderService
from shop.shopping_cart import ShoppingCart


def test_create_and_confirm_order():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000)
    cart.add_item("Keyboard", 30_000)
    service = OrderService()

    service.create_order(cart, "Lviv, 1")
    assert service.status() == "CREATED"
    assert service.total() == 68_000

    service.confirm()
    assert service.status() == "CONFIRMED"


def test_discount_and_delivery():
    cart = ShoppingCart()
    cart.add_item("Laptop", 110_000)
    cart.apply_discount(20)
    service = OrderService()

    service.create_order(cart, "Lviv, 1")

    assert cart.total() == 88_000
    assert service.status() == "CREATED"
    assert service.total() == 96_000


def test_empty_cart_rejected():
    cart = ShoppingCart()
    service = OrderService()

    with pytest.raises(ValueError):
        service.create_order(cart, "Lviv, 1")

    assert service.status() == "NEW"
    assert service.total() == 0


def test_cart_changes_do_not_change_fixed_order_amount():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000, 2)
    service = OrderService()
    service.create_order(cart, "Lviv, 1")

    cart.clear()
    cart.add_item("Laptop", 150_000)

    assert service.status() == "CREATED"
    assert service.total() == 68_000
