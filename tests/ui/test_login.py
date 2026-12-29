import pytest
from utils.driver_factory import create_driver
from config.settings import BASE_URL, VALID_USER, VALID_PASSWORD, LOCKED_USER
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    driver.quit()


def test_valid_login_opens_inventory(driver):
    login_page = LoginPage(driver)
    login_page.open(BASE_URL)
    login_page.login(VALID_USER, VALID_PASSWORD)
    assert "inventory" in driver.current_url


def test_locked_out_user_sees_error(driver):
    login_page = LoginPage(driver)
    login_page.open(BASE_URL)
    login_page.login(LOCKED_USER, VALID_PASSWORD)
    assert "locked out" in login_page.get_error_message()


def test_empty_username_shows_error(driver):
    login_page = LoginPage(driver)
    login_page.open(BASE_URL)
    login_page.login("", VALID_PASSWORD)
    assert "Username is required" in login_page.get_error_message()
