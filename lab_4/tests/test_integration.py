import pytest

from shop.cart import ShoppingCart
from shop.inventory import Inventory
from shop.order_service import OrderService
from shop.product import Product


def test_successful_laptop_order():
    laptop = Product("Laptop", 30000)
    inventory = Inventory()
    inventory.add_product(laptop, 5)
    cart = ShoppingCart()
    cart.add_product(laptop, 2)
    service = OrderService(inventory)

    order = service.create_order(cart)

    assert order["status"] == "created"
    assert order["total"] == 60000
    assert inventory.get_quantity(laptop) == 3
    assert cart.is_empty()
    assert service.get_order_count() == 1
    assert service.get_order(order["id"])["id"] == order["id"]


def test_insufficient_stock_does_not_change_state():
    laptop = Product("Laptop", 30000)
    inventory = Inventory()
    inventory.add_product(laptop, 2)
    cart = ShoppingCart()
    cart.add_product(laptop, 3)
    service = OrderService(inventory)

    with pytest.raises(ValueError):
        service.create_order(cart)

    assert service.get_order_count() == 0
    assert inventory.get_quantity(laptop) == 2
    assert cart.get_items()[laptop] == 3


def test_order_with_multiple_products():
    keyboard = Product("Keyboard", 1000)
    mouse = Product("Mouse", 500)
    inventory = Inventory()
    inventory.add_product(keyboard, 5)
    inventory.add_product(mouse, 5)
    cart = ShoppingCart()
    cart.add_product(keyboard, 2)
    cart.add_product(mouse, 1)
    service = OrderService(inventory)

    order = service.create_order(cart)

    assert order["total"] == 2500
    assert inventory.get_quantity(keyboard) == 3
    assert inventory.get_quantity(mouse) == 4
    assert order["status"] == "created"
    assert cart.is_empty()


def test_empty_cart_is_rejected():
    inventory = Inventory()
    cart = ShoppingCart()
    service = OrderService(inventory)

    with pytest.raises(ValueError):
        service.create_order(cart)

    assert service.get_order_count() == 0


def test_order_with_product_and_cart_discounts():
    monitor = Product("Monitor", 10000, discount_percent=10)
    inventory = Inventory()
    inventory.add_product(monitor, 5)
    cart = ShoppingCart()
    cart.add_product(monitor, 2)
    cart.set_coupon(10)
    service = OrderService(inventory)

    order = service.create_order(cart)

    assert order["status"] == "created"
    assert order["total"] == 16200
    assert inventory.get_quantity(monitor) == 3
    assert cart.is_empty()
    assert cart.get_total() == 0


def test_shortage_in_one_of_multiple_products_is_atomic():
    keyboard = Product("Keyboard", 1000)
    mouse = Product("Mouse", 500)
    inventory = Inventory()
    inventory.add_product(keyboard, 5)
    inventory.add_product(mouse, 1)
    cart = ShoppingCart()
    cart.add_product(keyboard, 2)
    cart.add_product(mouse, 3)
    service = OrderService(inventory)

    with pytest.raises(ValueError):
        service.create_order(cart)

    assert service.get_order_count() == 0
    assert inventory.get_quantity(keyboard) == 5
    assert inventory.get_quantity(mouse) == 1
    assert cart.get_item_count() == 5


def test_cart_coupon_is_cleared_after_order():
    keyboard = Product("Keyboard", 1000)
    inventory = Inventory()
    inventory.add_product(keyboard, 10)
    cart = ShoppingCart()
    cart.add_product(keyboard, 3)
    cart.set_coupon(10)
    service = OrderService(inventory)

    order = service.create_order(cart)

    assert order["status"] == "created"
    assert inventory.get_quantity(keyboard) == 7
    assert cart.is_empty()
    assert cart.get_item_count() == 0
    assert cart.get_total() == 0

    mouse = Product("Mouse", 500)
    cart.add_product(mouse)
    assert cart.get_total() == 500


def test_order_history_tracks_two_orders():
    keyboard = Product("Keyboard", 1000)
    mouse = Product("Mouse", 500)
    inventory = Inventory()
    inventory.add_product(keyboard, 10)
    inventory.add_product(mouse, 10)
    service = OrderService(inventory)

    cart1 = ShoppingCart()
    cart1.add_product(keyboard, 2)
    order1 = service.create_order(cart1)

    cart2 = ShoppingCart()
    cart2.add_product(mouse, 3)
    order2 = service.create_order(cart2)

    assert order1["status"] == "created"
    assert order2["status"] == "created"
    assert order1["id"] != order2["id"]
    assert service.get_order_count() == 2
    assert service.get_order(order1["id"])["total"] == 2000
    assert service.get_order(order2["id"])["total"] == 1500
    assert inventory.get_quantity(keyboard) == 8
    assert inventory.get_quantity(mouse) == 7


def test_get_unknown_order_raises_error():
    inventory = Inventory()
    service = OrderService(inventory)
    with pytest.raises(ValueError):
        service.get_order(999)
