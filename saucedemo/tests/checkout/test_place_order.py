import allure
import pytest
from playwright.sync_api import expect

from saucedemo.src.pages.LoginPage import LoginPage


@allure.epic("SauceDemo")
@allure.feature("Checkout")
@allure.story("Complete demo checkout")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("User can complete the demo checkout flow")
@pytest.mark.smoke
def test_place_order(set_up_tear_down) -> None:
    page = set_up_tear_down
    credentials = {"username": "standard_user", "password": "secret_sauce"}

    login_page = LoginPage(page)
    products_page = login_page.do_login(credentials)
    expect(products_page.product_header).to_have_text("Products")

    product_name = "Sauce Labs Fleece Jacket"
    checkout_page = (
        products_page.click_add_to_cart_or_remove(product_name)
        .click_cart_icon()
        .click_checkout_btn()
        .enter_checkout_details("Fn12", "Ln12", "00110707")
        .click_continue()
        .click_finish_btn()
    )

    expect(checkout_page.get_confirm_msg()).to_have_text("Thank you for your order!")
