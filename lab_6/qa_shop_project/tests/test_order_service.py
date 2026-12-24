import pytest

from shop.order_service import OrderService
from shop.shopping_cart import ShoppingCart


@pytest.fixture
def service():
    return OrderService()


@pytest.fixture
def cart():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000, 2)
    return cart


def test_new_order_state(service):
    assert service.status() == "NEW"
    assert service.total() == 0


def test_create_order(service, cart):
    service.create_order(cart, "Lviv, 1")
    assert service.status() == "CREATED"
    assert service.total() == 68_000


def test_create_order_from_empty_cart_raises(service):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        service.create_order(cart, "Lviv, 1")
    assert service.status() == "NEW"
    assert service.total() == 0


@pytest.mark.parametrize("address", ["", "   ", None, 123])
def test_create_order_with_invalid_address_raises(service, cart, address):
    with pytest.raises(ValueError):
        service.create_order(cart, address)
    assert service.status() == "NEW"
    assert service.total() == 0


def test_create_order_twice_raises_and_keeps_state(service, cart):
    service.create_order(cart, "Lviv, 1")
    with pytest.raises(ValueError):
        service.create_order(cart, "Kyiv, 2")
    assert service.status() == "CREATED"
    assert service.total() == 68_000


@pytest.mark.parametrize(
    "amount,expected",
    [(99_999, False), (100_000, True), (100_001, True)],
)
def test_free_delivery_boundary(service, amount, expected):
    assert service.is_free_delivery(amount) is expected


@pytest.mark.parametrize("amount", [-1, 1.5, True, "100000"])
def test_invalid_delivery_amount_raises(service, amount):
    with pytest.raises(ValueError):
        service.is_free_delivery(amount)


@pytest.mark.parametrize(
    "amount,expected",
    [(99_999, 8_000), (100_000, 0), (100_001, 0)],
)
def test_calculate_delivery_boundary(service, amount, expected):
    assert service.calculate_delivery(amount) == expected


def test_confirm_created_order(service, cart):
    service.create_order(cart, "Lviv, 1")
    service.confirm()
    assert service.status() == "CONFIRMED"


def test_confirm_twice_raises(service, cart):
    service.create_order(cart, "Lviv, 1")
    service.confirm()
    with pytest.raises(ValueError):
        service.confirm()
    assert service.status() == "CONFIRMED"


def test_cancel_created_order(service, cart):
    service.create_order(cart, "Lviv, 1")
    service.cancel()
    assert service.status() == "CANCELLED"


def test_cancel_twice_raises(service, cart):
    service.create_order(cart, "Lviv, 1")
    service.cancel()
    with pytest.raises(ValueError):
        service.cancel()
    assert service.status() == "CANCELLED"


def test_cancel_from_confirmed_is_forbidden(service, cart):
    service.create_order(cart, "Lviv, 1")
    service.confirm()
    with pytest.raises(ValueError):
        service.cancel()
    assert service.status() == "CONFIRMED"


def test_cancel_from_new_is_forbidden(service):
    with pytest.raises(ValueError):
        service.cancel()
    assert service.status() == "NEW"


def test_confirm_after_cancel_is_forbidden(service, cart):
    service.create_order(cart, "Lviv, 1")
    service.cancel()
    with pytest.raises(ValueError):
        service.confirm()
    assert service.status() == "CANCELLED"


def test_create_after_cancel_is_forbidden(service, cart):
    service.create_order(cart, "Lviv, 1")
    service.cancel()
    with pytest.raises(ValueError):
        service.create_order(cart, "Lviv, 2")
    assert service.status() == "CANCELLED"


def test_created_amount_is_fixed(service, cart):
    service.create_order(cart, "Lviv, 1")
    cart.clear()
    cart.add_item("Keyboard", 100_000)
    service.confirm()
    assert service.total() == 68_000
