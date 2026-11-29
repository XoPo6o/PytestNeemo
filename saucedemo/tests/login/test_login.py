import allure
import pytest
from playwright.sync_api import expect

from saucedemo.src.pages.LoginPage import LoginPage


@allure.epic("SauceDemo")
@allure.feature("Authentication")
@allure.story("Successful login")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Successful login with a standard user")
@pytest.mark.smoke
def test_login_with_standard_user(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "standard_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    products_page = login_page.do_login(credentials)

    expect(products_page.product_header).to_have_text("Products")


@allure.epic("SauceDemo")
@allure.feature("Authentication")
@allure.story("Invalid credentials")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Login is rejected for invalid credentials")
@pytest.mark.regression
def test_login_with_invalid_user(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "invalid_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    login_page.do_login(credentials)

    expect(login_page.err_msg_loc).to_contain_text(
        "Username and password do not match any user in this service"
    )


@allure.epic("SauceDemo")
@allure.feature("Authentication")
@allure.story("Required fields")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Login shows a validation error when username is empty")
@pytest.mark.regression
def test_login_with_empty_user(set_up_tear_down) -> None:
    page = set_up_tear_down

    login_page = LoginPage(page)
    login_page.click_login()

    expect(login_page.err_msg_loc).to_contain_text("Username is required")


@allure.epic("SauceDemo")
@allure.feature("Authorization")
@allure.story("Protected page")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Inventory page is protected from unauthenticated users")
@pytest.mark.regression
def test_access_inventory_without_login(set_up_tear_down) -> None:
    page = set_up_tear_down
    page.goto("https://www.saucedemo.com/inventory.html")

    login_page = LoginPage(page)

    expect(login_page.err_msg_loc).to_contain_text(
        "You can only access '/inventory.html' when you are logged in."
    )
