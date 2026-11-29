import pytest
from playwright.sync_api import expect

from saucedemo.src.pages.LoginPage import LoginPage


@pytest.mark.smoke
def test_add_to_cart(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "standard_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    products_page = login_page.do_login(credentials)
    expect(products_page.product_header).to_have_text("Products")

    product_name = "Sauce Labs Backpack"
    products_page.click_add_to_cart_or_remove(product_name)

    expect(products_page.get_add_remove_cart_locator(product_name)).to_have_text("Remove")


@pytest.mark.regression
def test_remove_product_from_cart(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "standard_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    products_page = login_page.do_login(credentials)
    expect(products_page.product_header).to_have_text("Products")

    product_name = "Sauce Labs Backpack"
    products_page.click_add_to_cart_or_remove(product_name)
    products_page.click_add_to_cart_or_remove(product_name)

    expect(products_page.get_add_remove_cart_locator(product_name)).to_have_text("Add to cart")
