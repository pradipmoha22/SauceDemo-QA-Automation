
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from playwright.sync_api import expect


def login_to_inventory(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")


def test_add_product_to_cart(page):
    login_to_inventory(page)

    inventory = InventoryPage(page)
    cart = CartPage(page)

    inventory.add_backpack_to_cart()

    expect(cart.cart_badge).to_have_text("1")


def test_open_cart_and_verify_product(page):
    login_to_inventory(page)

    inventory = InventoryPage(page)
    cart = CartPage(page)

    inventory.add_backpack_to_cart()
    cart.open_cart()

    expect(cart.product_names).to_have_text("Sauce Labs Backpack")


def test_remove_product_from_cart(page):
    login_to_inventory(page)

    inventory = InventoryPage(page)
    cart = CartPage(page)

    inventory.add_backpack_to_cart()
    cart.open_cart()

    cart.remove_backpack()

    expect(cart.cart_badge).to_be_hidden()
    expect(cart.product_names).to_have_count(0)
