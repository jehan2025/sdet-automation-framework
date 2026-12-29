from selenium.webdriver.common.by import By


class CartPage:
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver

    def get_item_names(self):
        elements = self.driver.find_elements(*self.CART_ITEM_NAMES)
        return [element.text for element in elements]
