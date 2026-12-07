from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ProductPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.app_package = "com.saucelabs.mydemoapp.android"

        self.add_to_cart_button = (
            AppiumBy.ID,
            f"{self.app_package}:id/cartBt",
        )
        self.cart_badge = (
            AppiumBy.ID,
            f"{self.app_package}:id/cartTV",
        )
        self.view_cart_button = (
            AppiumBy.ACCESSIBILITY_ID,
            "View cart",
        )

    def add_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.add_to_cart_button)
        ).click()

        self.wait.until(
            lambda current_driver: current_driver.find_element(
                *self.cart_badge
            ).text == "1"
        )

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.view_cart_button)
        ).click()