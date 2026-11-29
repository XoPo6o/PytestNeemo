from saucedemo.src.pages.CartPage import CartPage


class ProductListPage:
    def __init__(self, page):
        self.page = page
        self._products_header = page.locator("span.title")
        self._burger_menu = page.locator("#react-burger-menu-btn")
        self._logout_btn = page.locator("#logout_sidebar_link")
        self._cart_icon = page.locator("a.shopping_cart_link")

    @property
    def product_header(self):
        return self._products_header

    def click_burger_menu_btn(self):
        self._burger_menu.click()

    def click_logout(self):
        self._logout_btn.click()

    def do_logout(self):
        self.click_burger_menu_btn()
        self.click_logout()

    def get_add_remove_cart_locator(self, product):
        product_label = self.page.locator(
            f"//div[@class='inventory_item_label']//div[text()='{product}']"
        )
        return product_label.locator(
            "xpath=../../following-sibling::div//button"
        )

    def click_add_to_cart_or_remove(self, product):
        self.get_add_remove_cart_locator(product).click()
        return self

    def click_cart_icon(self):
        self._cart_icon.click()
        return CartPage(self.page)
