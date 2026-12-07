
from playwright.sync_api import Page


class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page

        # Checkout form elements
        self.checkout_button = page.locator(
            '[data-test="checkout"]'
        )

        self.first_name = page.locator(
            '[data-test="firstName"]'
        )

        self.last_name = page.locator(
            '[data-test="lastName"]'
        )

        self.postal_code = page.locator(
            '[data-test="postalCode"]'
        )

        self.continue_button = page.locator(
            '[data-test="continue"]'
        )

        self.finish_button = page.locator(
            '[data-test="finish"]'
        )

        self.confirmation_message = page.locator(
            '[data-test="complete-header"]'
        )
        self.checkout_overview = page.locator(
        '[data-test="checkout-summary-container"]'
         )

    def click_checkout(self):
        self.checkout_button.click()

    def enter_customer_details(self, first, last, postal):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)

    def click_continue(self):
        self.continue_button.click()

    def click_finish(self):
        self.finish_button.click()
