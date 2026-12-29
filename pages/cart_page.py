from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_item_names(self):
        self.wait.until(EC.visibility_of_element_located(self.CART_ITEM_NAMES))
        elements = self.driver.find_elements(*self.CART_ITEM_NAMES)
        return [element.text for element in elements]
