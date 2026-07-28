"""Page Object страницы корзины на сайте (/cart.html)."""

from playwright.sync_api import Page

from models import Product
from config import BASE_URL
from .base_page import BasePage


class CartPage(BasePage):
    """Страница корзины saucedemo.com."""

    path = "/cart.html"

    CART_LIST = "[data-test='cart-list']"
    CART_ITEM = ".cart_item"
    CHECKOUT_BUTTON = "[data-test='checkout']"

    def __init__(self, page: Page, base_url: str = BASE_URL):
        super().__init__(page, base_url)

    def wait_ready(self):
        self.page.wait_for_selector(self.CART_LIST, state="visible")

    def items_count(self) -> int:
        return self.locator(self.CART_ITEM).count()

    def remove_product(self, product: Product) -> None:
        """Удалить товар из корзины на сайте."""
        self.click(f"[data-test='{product.remove_button_id}']")

    def checkout(self) -> None:
        """Перейти к оформлению заказа."""
        self.click(self.CHECKOUT_BUTTON)
