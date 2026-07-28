"""Фасад приложения: удобный интерфейс для управления браузером и страницами."""

from playwright.sync_api import Playwright, Browser, BrowserContext, Page

from config import BASE_URL, DEFAULT_BROWSER, HEADLESS, SLOW_MO
from .login_page import LoginPage
from .inventory_page import InventoryPage
from .cart_page import CartPage
from .checkout_page import CheckoutPage


class SauceDemoApp:
    """Точка входа для автоматизации saucedemo.com."""

    def __init__(
        self,
        playwright: Playwright,
        browser_type: str = DEFAULT_BROWSER,
        base_url: str = BASE_URL,
        headless: bool = HEADLESS,
        slow_mo: int = SLOW_MO,
    ):
        self.playwright = playwright
        self.base_url = base_url
        browser_cls = getattr(playwright, browser_type)
        self.browser: Browser = browser_cls.launch(headless=headless, slow_mo=slow_mo)
        self.context: BrowserContext = self.browser.new_context(accept_downloads=True)
        self.page: Page = self.context.new_page()

        # Доступные страницы
        self.login = LoginPage(self.page, self.base_url)
        self.inventory = InventoryPage(self.page, self.base_url)
        self.cart = CartPage(self.page, self.base_url)
        self.checkout = CheckoutPage(self.page, self.base_url)

    def close(self):
        self.context.close()
        self.browser.close()
