import os
from selenium import webdriver


def create_driver():
    options = webdriver.ChromeOptions()
    if os.environ.get("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)
