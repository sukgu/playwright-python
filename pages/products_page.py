from playwright.sync_api import Page


class ProductsPage:
    INVENTORY_LIST = ".inventory_list"
    PRODUCT_CONTAINER_XPATH = "xpath=//div[text()=\"{product_name}\"]/ancestor::div[contains(@class, 'inventory_item')]"
    ADD_TO_CART_BUTTON_XPATH = "xpath=//div[text()=\"{product_name}\"]/ancestor::div[contains(@class, 'inventory_item')]//button[contains(text(), 'Add to cart')]"
    REMOVE_BUTTON_XPATH = "xpath=//div[text()=\"{product_name}\"]/following::button[contains(text(), 'Remove')][1]"
    CART_BADGE = ".shopping_cart_badge"
    PRODUCT_BUTTON_LABEL_XPATH = "xpath=//div[text()=\"{product_name}\"]/following::button[1]"

    def __init__(self, page: Page):
        self.page = page

    def is_at(self):
        return self.page.is_visible(self.INVENTORY_LIST)

    def add_product(self, product_name):
        self.page.click(self.ADD_TO_CART_BUTTON_XPATH.format(product_name=product_name))

    def is_product_in_cart(self, product_name):
        return self.page.is_visible(self.REMOVE_BUTTON_XPATH.format(product_name=product_name))

    def get_cart_count(self):
        badge = self.page.query_selector(self.CART_BADGE)
        if badge:
            count = badge.inner_text()
            return int(count) if count.isdigit() else 0
        return 0

    def get_product_button_label(self, product_name):
        button = self.page.query_selector(self.PRODUCT_BUTTON_LABEL_XPATH.format(product_name=product_name))
        return button.inner_text() if button else None

    def remove_product(self, product_name):
        self.page.click(self.REMOVE_BUTTON_XPATH.format(product_name=product_name))
