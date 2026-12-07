from pathlib import Path

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


APPIUM_SERVER_URL = "http://127.0.0.1:4723"
APP_PACKAGE = "com.saucelabs.mydemoapp.android"
APP_PATH = Path(__file__).resolve().parent / "app" / "mda-2.3.0-27.apk"

USERNAME_FIELD = f"{APP_PACKAGE}:id/nameET"
PASSWORD_FIELD = f"{APP_PACKAGE}:id/passwordET"
LOGIN_BUTTON = f"{APP_PACKAGE}:id/loginBtn"
ADD_TO_CART_BUTTON = f"{APP_PACKAGE}:id/cartBt"
CART_BADGE = f"{APP_PACKAGE}:id/cartTV"
CART_ITEM_COUNT = f"{APP_PACKAGE}:id/itemsTV"
CART_TOTAL_PRICE = f"{APP_PACKAGE}:id/totalPriceTV"

BACKPACK_IMAGE_XPATH = (
    "//android.widget.TextView[@text='Sauce Labs Backpack']"
    f"/preceding-sibling::android.widget.ImageView[@resource-id='{APP_PACKAGE}:id/productIV']"
)


def create_driver():
    assert APP_PATH.is_file(), f"APK not found: {APP_PATH}"

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "emulator-5554"
    options.udid = "emulator-5554"
    options.app = str(APP_PATH)
    options.no_reset = False

    return webdriver.Remote(
        command_executor=APPIUM_SERVER_URL,
        options=options,
    )


def open_login_screen(driver):
    if driver.find_elements(AppiumBy.ID, USERNAME_FIELD):
        return

    menu = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, "View menu")
        )
    )
    menu.click()

    login_item = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")
        )
    )
    login_item.click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((AppiumBy.ID, USERNAME_FIELD))
    )


def open_backpack_detail(driver):
    backpack_image = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (AppiumBy.XPATH, BACKPACK_IMAGE_XPATH)
        )
    )
    backpack_image.click()

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, ADD_TO_CART_BUTTON)
        )
    )


def test_valid_login_opens_catalog():
    driver = create_driver()

    try:
        open_login_screen(driver)

        username = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ID, USERNAME_FIELD))
        )
        username.send_keys("bod@example.com")

        password = driver.find_element(AppiumBy.ID, PASSWORD_FIELD)
        password.send_keys("10203040")

        driver.find_element(AppiumBy.ID, LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            lambda current_driver: "Products" in current_driver.page_source
        )
        assert "Products" in driver.page_source
    finally:
        driver.quit()


def test_locked_user_login_shows_error():
    driver = create_driver()

    try:
        open_login_screen(driver)

        username = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ID, USERNAME_FIELD))
        )
        username.send_keys("alice@example.com")

        password = driver.find_element(AppiumBy.ID, PASSWORD_FIELD)
        password.send_keys("10203040")

        driver.find_element(AppiumBy.ID, LOGIN_BUTTON).click()

        expected_error = "Sorry this user has been locked out."
        WebDriverWait(driver, 10).until(
            lambda current_driver: expected_error in current_driver.page_source
        )
        assert expected_error in driver.page_source
    finally:
        driver.quit()


def test_catalog_opens_backpack_detail():
    driver = create_driver()

    try:
        open_backpack_detail(driver)

        detail_source = driver.page_source
        assert "Sauce Labs Backpack" in detail_source
        assert "Add to cart" in detail_source
    finally:
        driver.quit()


def test_add_backpack_to_cart():
    driver = create_driver()

    try:
        open_backpack_detail(driver)

        driver.find_element(AppiumBy.ID, ADD_TO_CART_BUTTON).click()

        WebDriverWait(driver, 10).until(
            lambda current_driver: current_driver.find_element(
                AppiumBy.ID, CART_BADGE
            ).text == "1"
        )

        cart_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (AppiumBy.ACCESSIBILITY_ID, "View cart")
            )
        )
        cart_button.click()

        WebDriverWait(driver, 10).until(
            lambda current_driver: (
                "My Cart" in current_driver.page_source
                and "Sauce Labs Backpack" in current_driver.page_source
            )
        )

        cart_source = driver.page_source
        assert "1 Items" in cart_source
        assert "$ 29.99" in cart_source
    finally:
        driver.quit()