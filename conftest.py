
import pytest
from playwright.sync_api import sync_playwright, Page

@pytest.fixture(scope='session')
def browser():
	with sync_playwright() as p:
		browser = p.chromium.launch(headless=False)
		yield browser
		browser.close()

@pytest.fixture
def browser_page(browser):
	page = browser.new_page()
	yield page
	page.close()
