import pytest
from utils.driver_factory import create_driver
from config.settings import BASE_URL, VALID_USER, VALID_PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    driver.quit()


@pytest.fixture
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.open(BASE_URL)
    login_page.login(VALID_USER, VALID_PASSWORD)
    return driver


def test_add_backpack_updates_cart_badge(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    inventory.add_backpack_to_cart()
    assert inventory.get_cart_count() == "1"


def test_backpack_appears_in_cart(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    inventory.add_backpack_to_cart()
    inventory.open_cart()
    cart = CartPage(logged_in_driver)
    assert "Sauce Labs Backpack" in cart.get_item_names()
