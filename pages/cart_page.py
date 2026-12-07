
from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.cart_link = page.locator(
            '[data-test="shopping-cart-link"]'
        )

        self.cart_badge = page.locator(
            '[data-test="shopping-cart-badge"]'
        )

        self.cart_items = page.locator(
            '[data-test="inventory-item"]'
        )

        # Locate only the backpack product
        self.product_names = page.get_by_text(
            "Sauce Labs Backpack",
            exact=True
        )

        self.remove_backpack_button = page.locator(
            '[data-test="remove-sauce-labs-backpack"]'
        )

    def open_cart(self):
        self.cart_link.click()

    def get_cart_count(self):
        return self.cart_badge.text_content()

    def get_cart_product_names(self):
        return self.product_names.all_text_contents()

    def remove_backpack(self):
        self.remove_backpack_button.click()
