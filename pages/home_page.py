from playwright.sync_api import Page

class HomePage:
    PRODUCTS_TITLE = ".title"
    INVENTORY_LIST = ".inventory_list"
    PRODUCTS_URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page

    def is_products_title_visible(self) -> bool:
        return self.page.is_visible(self.PRODUCTS_TITLE)

    def is_inventory_list_visible(self) -> bool:
        return self.page.is_visible(self.INVENTORY_LIST)

    def go_to_products(self):
        self.page.goto(self.PRODUCTS_URL)
