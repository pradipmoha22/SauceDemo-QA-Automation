
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from playwright.sync_api import expect


def login_to_inventory(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")


def test_inventory_page_opens(page):
    login_to_inventory(page)

    inventory = InventoryPage(page)

    expect(inventory.inventory_container).to_be_visible()


def test_sort_products_price_low_to_high(page):
    login_to_inventory(page)

    inventory = InventoryPage(page)
    inventory.sort_price_low_to_high()

    prices = inventory.get_product_prices()

    numeric_prices = [
        float(price.replace("$", ""))
        for price in prices
    ]

    assert numeric_prices == sorted(numeric_prices)


def test_sort_products_name_z_to_a(page):
    login_to_inventory(page)

    inventory = InventoryPage(page)
    inventory.sort_name_z_to_a()

    names = inventory.get_product_names()

    assert names == sorted(names, reverse=True)
