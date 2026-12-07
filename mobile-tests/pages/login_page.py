from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.app_package = "com.saucelabs.mydemoapp.android"

        self.username_field = (
            AppiumBy.ID,
            f"{self.app_package}:id/nameET",
        )
        self.password_field = (
            AppiumBy.ID,
            f"{self.app_package}:id/passwordET",
        )
        self.login_button = (
            AppiumBy.ID,
            f"{self.app_package}:id/loginBtn",
        )
        self.menu_button = (
            AppiumBy.ACCESSIBILITY_ID,
            "View menu",
        )
        self.login_menu_item = (
            AppiumBy.ACCESSIBILITY_ID,
            "Login Menu Item",
        )

    def open(self):
        if self.driver.find_elements(*self.username_field):
            return

        self.wait.until(
            EC.element_to_be_clickable(self.menu_button)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.login_menu_item)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.username_field)
        )

    def login(self, username, password):
        username_input = self.wait.until(
            EC.element_to_be_clickable(self.username_field)
        )
        username_input.send_keys(username)

        password_input = self.driver.find_element(*self.password_field)
        password_input.send_keys(password)

        self.driver.find_element(*self.login_button).click()

    def catalog_is_open(self):
        self.wait.until(
            lambda current_driver: "Products" in current_driver.page_source
        )
        return "Products" in self.driver.page_source

    def locked_user_error_is_visible(self):
        expected_error = "Sorry this user has been locked out."

        self.wait.until(
            lambda current_driver: expected_error
            in current_driver.page_source
        )
        return expected_error in self.driver.page_source