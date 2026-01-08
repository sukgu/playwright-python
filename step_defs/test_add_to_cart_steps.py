from pytest_bdd import scenarios, given, when, then
import pytest
import asyncio
from playwright.sync_api import sync_playwright
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
import pytest

from pytest_bdd import scenario

@scenario('../features/add_to_cart.feature', 'Add product and verify cart and button')
def test_add_product_and_verify_cart_and_button():
    pass

@pytest.fixture
def products_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        login_page = LoginPage(page)
        login_page.load()
        login_page.login('standard_user', 'secret_sauce')
        home_page = HomePage(page)
        home_page.go_to_products()
        products_page = ProductsPage(page)
        yield browser, products_page
        browser.close()

@given('I am on the products page')
def step_on_products_page(products_page):
    browser, products_page = products_page
    result = products_page.is_at()
    print('is_at result:', result)
    assert result

@when('I add a product to the cart')
def step_add_product(products_page):
    browser, products_page = products_page
    products_page.add_product('Sauce Labs Backpack')

@then('the product is added to the cart')
def step_product_added(products_page):
    browser, products_page = products_page
    assert products_page.is_product_in_cart('Sauce Labs Backpack')

@then('the cart item count increases')
def step_cart_count_increases(products_page):
    browser, products_page = products_page
    assert products_page.get_cart_count() > 0

@then('the product button label changes to "Remove"')
def step_button_label_remove(products_page):
    browser, products_page = products_page
    assert products_page.get_product_button_label('Sauce Labs Backpack') == 'Remove'

@when('I remove the product from the cart')
def step_remove_product(products_page):
    browser, products_page = products_page
    products_page.remove_product('Sauce Labs Backpack')

@then('the product is removed from the cart')
def step_product_removed(products_page):
    browser, products_page = products_page
    assert not products_page.is_product_in_cart('Sauce Labs Backpack')

@then('the cart item count decreases')
def step_cart_count_decreases(products_page):
    browser, products_page = products_page
    assert products_page.get_cart_count() == 0

@then('the product button label changes to "Add to cart"')
def step_button_label_add(products_page):
    browser, products_page = products_page
    assert products_page.get_product_button_label('Sauce Labs Backpack') == 'Add to cart'
