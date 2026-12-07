
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from playwright.sync_api import expect


def test_successful_checkout(page):

    # Step 1: Login
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    # Step 2: Add product to cart
    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()

    # Step 3: Open cart
    cart = CartPage(page)
    cart.open_cart()

    expect(cart.product_names).to_have_text(
        "Sauce Labs Backpack"
    )

    # Step 4: Start checkout
    checkout = CheckoutPage(page)
    checkout.click_checkout()

    # Step 5: Enter customer details
    checkout.enter_customer_details(
        "Pradip",
        "Mohalkar",
        "414201"
    )

    # Step 6: Continue to checkout overview
    checkout.click_continue()

    expect(checkout.checkout_overview).to_be_visible()

    # Step 7: Verify product in checkout overview
    expect(cart.product_names).to_have_text(
        "Sauce Labs Backpack"
    )

    # Step 8: Finish checkout
    checkout.click_finish()

    # Step 9: Verify order confirmation
    expect(checkout.confirmation_message).to_have_text(
        "Thank you for your order!"
    )
