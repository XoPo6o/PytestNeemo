import pytest
from playwright.sync_api import expect

from saucedemo.src.pages.LoginPage import LoginPage


@pytest.mark.regression
def test_logout(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "standard_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    products_page = login_page.do_login(credentials)
    products_page.do_logout()

    expect(login_page.login_button).to_have_text("Login")
