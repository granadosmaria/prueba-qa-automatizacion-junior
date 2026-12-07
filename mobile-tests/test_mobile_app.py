from pathlib import Path

from appium import webdriver
from appium.options.android import UiAutomator2Options

from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from test_data import (
    DEMO_PASSWORD,
    EXPECTED_CATALOG_TITLE,
    LOCKED_USERNAME,
    VALID_USERNAME,
)


APP_PACKAGE = "com.saucelabs.mydemoapp.android"
APPIUM_SERVER_URL = "http://127.0.0.1:4723"
APP_PATH = Path(__file__).resolve().parent / "app" / "mda-2.3.0-27.apk"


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


def test_valid_login_opens_catalog():
    driver = create_driver()

    try:
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(VALID_USERNAME, DEMO_PASSWORD)

        assert login_page.catalog_is_open()
        assert EXPECTED_CATALOG_TITLE in driver.page_source
    finally:
        driver.quit()


def test_locked_user_login_shows_error():
    driver = create_driver()

    try:
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(LOCKED_USERNAME, DEMO_PASSWORD)

        assert login_page.locked_user_error_is_visible()
    finally:
        driver.quit()


def test_catalog_opens_backpack_detail():
    driver = create_driver()

    try:
        catalog_page = CatalogPage(driver)

        assert catalog_page.open_backpack_detail()
    finally:
        driver.quit()


def test_add_backpack_to_cart():
    driver = create_driver()

    try:
        catalog_page = CatalogPage(driver)
        assert catalog_page.open_backpack_detail()

        product_page = ProductPage(driver)
        product_page.add_to_cart()
        product_page.open_cart()

        cart_page = CartPage(driver)
        assert cart_page.backpack_and_totals_are_correct()
    finally:
        driver.quit()