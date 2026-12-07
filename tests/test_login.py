
from pages.login_page import LoginPage
from playwright.sync_api import expect


def test_valid_login(page):
    # Create LoginPage object
    login_page = LoginPage(page)

    # Open website
    login_page.open()

    # Enter valid credentials
    login_page.login("standard_user", "secret_sauce")

    # Verify successful login
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
def test_invalid_login(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("wrong_user", "wrong_password")

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_locked_out_user(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Sorry, this user has been locked out."
    )

