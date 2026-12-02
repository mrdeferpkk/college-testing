import pytest

from shop.product import Product


def test_product_is_created_with_name_and_price():
    product = Product("Keyboard", 1000)
    assert product.name == "Keyboard"
    assert product.price == 1000


def test_product_with_zero_price_raises_error():
    with pytest.raises(ValueError):
        Product("Keyboard", 0)


@pytest.mark.parametrize("name", ["", "   ", None, 123])
def test_empty_or_invalid_name_raises_error(name):
    with pytest.raises(ValueError):
        Product(name, 100)


@pytest.mark.parametrize("price", [0, -10, "100", float("inf")])
def test_invalid_price_raises_error(price):
    with pytest.raises(ValueError):
        Product("Keyboard", price)


def test_product_category_is_trimmed():
    product = Product("Keyboard", 1000, "  Peripherals  ")
    assert product.category == "Peripherals"


@pytest.mark.parametrize("category", ["", "   ", None, 123])
def test_invalid_category_raises_error(category):
    with pytest.raises(ValueError):
        Product("Keyboard", 1000, category)


def test_discount_changes_final_price():
    product = Product("Keyboard", 1000, discount_percent=10)
    assert product.discount_percent == 10
    assert product.get_final_price() == 900


def test_zero_discount_keeps_price():
    product = Product("Keyboard", 1000, discount_percent=0)
    assert product.get_final_price() == 1000


def test_set_discount_updates_price():
    product = Product("Keyboard", 1000)
    product.set_discount(50)
    assert product.get_final_price() == 500


@pytest.mark.parametrize("discount", [-1, 51, "10", None])
def test_invalid_discount_raises_error(discount):
    with pytest.raises(ValueError):
        Product("Keyboard", 1000, discount_percent=discount)


def test_category_check_is_case_insensitive():
    product = Product("Keyboard", 1000, "Peripherals")
    assert product.is_in_category("peripherals")
    assert product.is_in_category("  PERIPHERALS ")
    assert not product.is_in_category("Computers")
