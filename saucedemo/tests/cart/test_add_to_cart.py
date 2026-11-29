import allure
import pytest
from playwright.sync_api import expect

from saucedemo.src.pages.LoginPage import LoginPage


@allure.epic("SauceDemo")
@allure.feature("Shopping cart")
@allure.story("Add product")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("User can add a product to the cart")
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


@allure.epic("SauceDemo")
@allure.feature("Shopping cart")
@allure.story("Remove product")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("User can remove a product from the cart")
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
