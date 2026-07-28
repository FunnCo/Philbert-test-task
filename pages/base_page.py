"""Базовый класс Page Object для работы с Playwright."""

from playwright.sync_api import Page

from config import BASE_URL


class BasePage:
    """Общий интерфейс для всех страниц приложения."""

    path = "/"

    def __init__(self, page: Page, base_url: str = BASE_URL):
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path: str = ""):
        """Открыть страницу по относительному пути."""
        self.page.goto(f"{self.base_url}{path or self.path}")
        self.wait_ready()

    def wait_ready(self):
        """Дождаться загрузки страницы. Переопределяется в наследниках."""
        self.page.wait_for_load_state("networkidle")

    def locator(self, selector: str):
        return self.page.locator(selector)

    def fill(self, selector: str, value: str):
        self.locator(selector).fill(value)

    def click(self, selector: str):
        self.locator(selector).click()

    def is_visible(self, selector: str, timeout: int = 5000) -> bool:
        try:
            self.page.wait_for_selector(selector, state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def get_text(self, selector: str) -> str:
        return self.locator(selector).inner_text()
