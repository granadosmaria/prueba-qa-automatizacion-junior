from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CatalogPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.app_package = "com.saucelabs.mydemoapp.android"

        self.backpack_image = (
            AppiumBy.XPATH,
            (
                "//android.widget.TextView"
                "[@text='Sauce Labs Backpack']"
                "/preceding-sibling::android.widget.ImageView"
                f"[@resource-id='{self.app_package}:id/productIV']"
            ),
        )
        self.add_to_cart_button = (
            AppiumBy.ID,
            f"{self.app_package}:id/cartBt",
        )

    def open_backpack_detail(self):
        self.wait.until(
            EC.element_to_be_clickable(self.backpack_image)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.add_to_cart_button)
        )

        return (
            "Sauce Labs Backpack" in self.driver.page_source
            and "Add to cart" in self.driver.page_source
        )