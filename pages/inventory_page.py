"""Page Object страницы каталога товаров (после авторизации)."""

from typing import List

from playwright.sync_api import Page

from models import Product
from config import BASE_URL
from .base_page import BasePage


class InventoryPage(BasePage):
    """Страница /inventory.html."""

    path = "/inventory.html"

    TITLE = "[data-test='title']"
    INVENTORY_LIST = "[data-test='inventory-list']"
    INVENTORY_ITEM = ".inventory_item"
    ITEM_NAME = "[data-test='inventory-item-name']"
    ITEM_DESC = "[data-test='inventory-item-desc']"
    ITEM_PRICE = "[data-test='inventory-item-price']"
    CART_BADGE = "[data-test='shopping-cart-badge']"
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def __init__(self, page: Page, base_url: str = BASE_URL):
        super().__init__(page, base_url)

    def wait_ready(self):
        self.page.wait_for_selector(self.INVENTORY_LIST, state="visible")

    def title_text(self) -> str:
        return self.get_text(self.TITLE)

    def get_products(self) -> List[Product]:
        """Считать все товары, представленные на витрине."""
        products = []
        items = self.locator(self.INVENTORY_ITEM)
        for i in range(items.count()):
            item = items.nth(i)
            price_text = item.locator(self.ITEM_PRICE).inner_text()
            products.append(
                Product(
                    name=item.locator(self.ITEM_NAME).inner_text(),
                    description=item.locator(self.ITEM_DESC).inner_text(),
                    price=float(price_text.lstrip("$")),
                    button_id=item.locator("button").get_attribute("data-test"),
                )
            )
        return products

    def add_to_cart(self, product: Product) -> None:
        """Добавить товар в корзину на сайте."""
        self.click(f"[data-test='{product.button_id}']")

    def cart_badge_count(self) -> int:
        """Количество товаров в корзине по бейджу на сайте (0, если бейджа нет)."""
        badge = self.locator(self.CART_BADGE)
        if badge.count() == 0:
            return 0
        return int(badge.inner_text())

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.page.wait_for_selector(self.LOGOUT_LINK, state="visible")
        self.click(self.LOGOUT_LINK)
