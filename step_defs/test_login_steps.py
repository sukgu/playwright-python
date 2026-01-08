
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from playwright.sync_api import sync_playwright, Page
from pages.login_page import LoginPage
from pages.home_page import HomePage

scenarios('../features/login.feature')


# Fixture for Playwright page
@pytest.fixture
def browser_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()

@given('the user is on the login page')
def user_on_login_page(browser_page):
    login_page = LoginPage(browser_page)
    login_page.load()
    browser_page.context.login_page = login_page

@when(parsers.parse('the user logs in with username "{username}" and password "{password}"'))
def user_logs_in(browser_page, username, password):
    login_page = LoginPage(browser_page)
    login_page.login(username, password)
    browser_page.context.home_page = HomePage(browser_page)

@then('the user should see the home page with products listed')
def user_sees_home_page(browser_page):
    home_page = HomePage(browser_page)
    assert home_page.is_products_title_visible(), "Products title is not visible on home page."
    assert home_page.is_inventory_list_visible(), "Product list is not visible on home page."
