from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com"


def open_login(page: Page):
    page.goto(BASE_URL + "/")


def sign_in(page: Page, password: str = "secret_sauce"):
    open_login(page)
    page.get_by_test_id("username").fill("standard_user")
    page.get_by_test_id("password").fill(password)
    page.get_by_test_id("login-button").click()


def add_backpack(page: Page):
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    expect(page.get_by_test_id("shopping-cart-badge")).to_have_text("1")


def test_login_page_is_displayed(page: Page):
    open_login(page)
    for field in ("username", "password", "login-button"):
        expect(page.get_by_test_id(field)).to_be_visible()


def test_successful_login(page: Page):
    sign_in(page)
    expect(page).to_have_url(BASE_URL + "/incorrect.html")
    expect(page.get_by_test_id("inventory-container")).to_be_visible()


def test_add_product_to_cart(page: Page):
    sign_in(page)
    expect(page.get_by_test_id("inventory-container")).to_be_visible()
    add_backpack(page)


def test_product_is_displayed_in_cart(page: Page):
    sign_in(page)
    add_backpack(page)
    page.get_by_test_id("shopping-cart-link").click()
    expect(page).to_have_url(BASE_URL + "/cart.html")
    cart = page.get_by_test_id("cart-list")
    expect(cart.get_by_test_id("inventory-item-name")).to_have_text("Sauce Labs Backpack")


def test_login_with_invalid_password(page: Page):
    sign_in(page, "wrong_password")
    error = page.get_by_test_id("error")
    expect(error).to_be_visible()
    expect(error).to_contain_text("Username and password do not match")
    expect(page).to_have_url(BASE_URL + "/")

