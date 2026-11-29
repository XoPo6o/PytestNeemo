import pytest
from playwright.sync_api import expect

from saucedemo.src.pages.LoginPage import LoginPage


@pytest.mark.smoke
def test_login_with_standard_user(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "standard_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    products_page = login_page.do_login(credentials)

    expect(products_page.product_header).to_have_text("Products")


@pytest.mark.regression
def test_login_with_invalid_user(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "invalid_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    login_page.do_login(credentials)

    expect(login_page.err_msg_loc).to_contain_text(
        "Username and password do not match any user in this service"
    )


@pytest.mark.regression
def test_login_with_empty_user(set_up_tear_down) -> None:
    page = set_up_tear_down

    login_page = LoginPage(page)
    login_page.click_login()

    expect(login_page.err_msg_loc).to_contain_text("Username is required")


@pytest.mark.regression
def test_access_inventory_without_login(set_up_tear_down) -> None:
    page = set_up_tear_down
    page.goto("https://www.saucedemo.com/inventory.html")

    login_page = LoginPage(page)

    expect(login_page.err_msg_loc).to_contain_text(
        "You can only access '/inventory.html' when you are logged in."
    )
