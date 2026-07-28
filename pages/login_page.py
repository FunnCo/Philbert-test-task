"""Page Object страницы авторизации."""

from typing import List

from playwright.sync_api import Page

from config import BASE_URL
from .base_page import BasePage


class LoginPage(BasePage):
    """Страница входа saucedemo.com."""

    path = "/"

    # Селекторы
    USERNAME_INPUT = "[data-test='username']"
    PASSWORD_INPUT = "[data-test='password']"
    LOGIN_BUTTON = "[data-test='login-button']"
    ERROR_MESSAGE = "[data-test='error']"
    CREDENTIALS_CONTAINER = "[data-test='login-credentials']"
    PASSWORD_CONTAINER = "[data-test='login-password']"

    def __init__(self, page: Page, base_url: str = BASE_URL):
        super().__init__(page, base_url)

    def wait_ready(self):
        self.page.wait_for_selector(self.USERNAME_INPUT, state="visible")

    def fill_username(self, username: str):
        self.fill(self.USERNAME_INPUT, username)

    def fill_password(self, password: str):
        self.fill(self.PASSWORD_INPUT, password)

    def submit(self):
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def get_all_usernames(self) -> List[str]:
        """Прочитать список допустимых логинов со страницы."""
        text = self.get_text(self.CREDENTIALS_CONTAINER)
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        # Первая строка — заголовок, остальные — логины
        return [line for line in lines if line != "Accepted usernames are:"]

    def get_password(self) -> str:
        """Прочитать пароль со страницы."""
        text = self.get_text(self.PASSWORD_CONTAINER)
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        password = lines[-1] if lines else ""
        if not password:
            raise RuntimeError("Не удалось извлечь пароль со страницы авторизации")
        return password

    def get_first_username(self) -> str:
        usernames = self.get_all_usernames()
        if not usernames:
            raise RuntimeError("Не удалось извлечь логины со страницы авторизации")
        return usernames[0]

    def login(self, username: str | None = None, password: str | None = None) -> None:
        """
        Авторизоваться на сайте.

        Если логин/пароль не переданы, берутся со страницы авторизации.
        """
        if username is None:
            username = self.get_first_username()
        if password is None:
            password = self.get_password()

        self.fill_username(username)
        self.fill_password(password)
        self.submit()
