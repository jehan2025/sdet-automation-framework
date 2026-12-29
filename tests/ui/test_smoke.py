from config.settings import BASE_URL
from utils.driver_factory import create_driver


def test_site_loads():
    driver = create_driver()
    try:
        driver.get(BASE_URL)
        assert "Swag Labs" in driver.title
    finally:
        driver.quit()
