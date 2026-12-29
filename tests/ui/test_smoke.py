from selenium import webdriver
from config.settings import BASE_URL

def test_site_loads():
    driver = webdriver.Chrome()
    try:
        driver.get(BASE_URL)
        assert "Swag Labs" in driver.title
    finally:
        driver.quit()
