
from playwright.sync_api import Page


class InventoryPage:

    def __init__(self, page: Page):
        self.page = page

        # Inventory elements
        self.inventory_container = page.locator(
            '[data-test="inventory-container"]'
        )

        self.sort_dropdown = page.locator(
            '[data-test="product-sort-container"]'
        )

        self.product_prices = page.locator(
            '[data-test="inventory-item-price"]'
        )

        self.product_names = page.locator(
            '[data-test="inventory-item-name"]'
        )
        self.add_backpack_button = self.page.locator(
            '[data-test="add-to-cart-sauce-labs-backpack"]'
        )

    # Verify inventory page is open
    def is_inventory_open(self):
        return self.inventory_container.is_visible()

    # Sort products by price: low to high
    def sort_price_low_to_high(self):
        self.sort_dropdown.select_option("lohi")

    # Sort products by name: Z to A
    def sort_name_z_to_a(self):
        self.sort_dropdown.select_option("za")

    # Get all product prices
    def get_product_prices(self):
        return self.product_prices.all_text_contents()

    # Get all product names
    def get_product_names(self):
        return self.product_names.all_text_contents()
    def add_backpack_to_cart(self):
        self.add_backpack_button.click()