from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.app_package = "com.saucelabs.mydemoapp.android"

        self.item_count = (
            AppiumBy.ID,
            f"{self.app_package}:id/itemsTV",
        )
        self.total_price = (
            AppiumBy.ID,
            f"{self.app_package}:id/totalPriceTV",
        )

    def backpack_and_totals_are_correct(self):
        self.wait.until(
            lambda current_driver: (
                "My Cart" in current_driver.page_source
                and "Sauce Labs Backpack" in current_driver.page_source
            )
        )

        item_count_text = self.driver.find_element(
            *self.item_count
        ).text
        total_price_text = self.driver.find_element(
            *self.total_price
        ).text

        return (
            item_count_text == "1 Items"
            and total_price_text == "$ 29.99"
        )