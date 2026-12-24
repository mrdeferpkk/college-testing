import pytest

from shop.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_new_cart_is_empty(cart):
    assert cart.item_count() == 0
    assert cart.subtotal() == 0
    assert cart.total() == 0


def test_add_item(cart):
    cart.add_item("Mouse", 30_000, 2)
    assert cart.item_count() == 2
    assert cart.subtotal() == 60_000


def test_add_multiple_items(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Keyboard", 50_000)
    assert cart.item_count() == 3
    assert cart.subtotal() == 110_000


def test_readding_same_item_increases_quantity(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Mouse", 30_000)
    assert cart.item_count() == 3
    assert cart.subtotal() == 90_000


def test_readding_with_different_price_raises_and_keeps_state(cart):
    cart.add_item("Mouse", 30_000, 2)
    with pytest.raises(ValueError):
        cart.add_item("Mouse", 31_000)
    assert cart.item_count() == 2
    assert cart.subtotal() == 60_000


@pytest.mark.parametrize("name", ["", "   ", None, 123])
def test_invalid_name_raises(cart, name):
    with pytest.raises(ValueError):
        cart.add_item(name, 30_000)
    assert cart.item_count() == 0


@pytest.mark.parametrize("price", [0, -1, 2.5, True, "30000"])
def test_invalid_price_raises(cart, price):
    with pytest.raises(ValueError):
        cart.add_item("Mouse", price)
    assert cart.item_count() == 0


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True, "1"])
def test_invalid_quantity_raises(cart, quantity):
    with pytest.raises(ValueError):
        cart.add_item("Mouse", 30_000, quantity)
    assert cart.item_count() == 0


def test_remove_item(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.remove_item("Mouse")
    assert cart.item_count() == 0
    assert cart.subtotal() == 0


@pytest.mark.parametrize("name", ["Mouse", None, 123])
def test_remove_missing_or_non_string_item_raises(cart, name):
    with pytest.raises(ValueError):
        cart.remove_item(name)


def test_update_quantity(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.update_quantity("Mouse", 4)
    assert cart.item_count() == 4
    assert cart.subtotal() == 120_000


@pytest.mark.parametrize("name", ["Mouse", None, 123])
def test_update_missing_or_non_string_item_raises(cart, name):
    with pytest.raises(ValueError):
        cart.update_quantity(name, 2)


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True, "2"])
def test_invalid_update_quantity_keeps_state(cart, quantity):
    cart.add_item("Mouse", 30_000, 2)
    with pytest.raises(ValueError):
        cart.update_quantity("Mouse", quantity)
    assert cart.item_count() == 2
    assert cart.subtotal() == 60_000


@pytest.mark.parametrize("percent", [0, 10, 30])
def test_apply_discount_accepts_valid_values(cart, percent):
    cart.apply_discount(percent)
    cart.add_item("Mouse", 30_000)
    assert cart.total() == 30_000 - 30_000 * percent // 100


def test_apply_discount_replaces_previous_discount(cart):
    cart.add_item("Mouse", 30_000)
    cart.apply_discount(10)
    cart.apply_discount(20)
    assert cart.total() == 24_000


@pytest.mark.parametrize("percent", [-1, 31, 1.5, True, "10"])
def test_invalid_discount_raises(cart, percent):
    with pytest.raises(ValueError):
        cart.apply_discount(percent)
    assert cart.total() == 0


def test_discount_can_be_applied_to_empty_cart(cart):
    cart.apply_discount(20)
    assert cart.total() == 0


def test_total_uses_floor_discount_in_cents(cart):
    cart.add_item("Mouse", 110_000)
    cart.apply_discount(20)
    assert cart.total() == 88_000


def test_clear_removes_items_and_discount(cart):
    cart.add_item("Mouse", 30_000)
    cart.apply_discount(20)
    cart.clear()
    assert cart.item_count() == 0
    assert cart.subtotal() == 0
    assert cart.total() == 0


def test_clear_is_repeatable(cart):
    cart.clear()
    cart.clear()
    assert cart.item_count() == 0
