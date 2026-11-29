import allure

from saucedemo.src.pages.ProductListPage import ProductListPage


class LoginPage:
    def __init__(self, page):
        self.page = page
        self._username = page.get_by_placeholder("Username")
        self._password = page.get_by_placeholder("Password")
        self._login_btn = page.get_by_role("button", name="Login")
        self._error_message = page.locator("[data-test='error']")

    @allure.step("Enter username")
    def enter_username(self, username):
        self._username.fill(username)

    @allure.step("Enter password")
    def enter_password(self, password):
        self._password.fill(password)

    @allure.step("Click Login")
    def click_login(self):
        self._login_btn.click()

    @allure.step("Log in with provided credentials")
    def do_login(self, credentials):
        self.enter_username(credentials["username"])
        self.enter_password(credentials["password"])
        self.click_login()
        return ProductListPage(self.page)

    @property
    def err_msg_loc(self):
        return self._error_message

    @property
    def login_button(self):
        return self._login_btn
