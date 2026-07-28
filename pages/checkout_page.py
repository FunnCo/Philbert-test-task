"""Page Object шагов оформления заказа (checkout) и чека."""

from playwright.sync_api import Page

from models import OrderSummary
from config import BASE_URL
from .base_page import BasePage


class CheckoutPage(BasePage):
    """Оформление заказа: форма -> обзор -> подтверждение."""

    # Шаг 1: форма покупателя
    FIRST_NAME = "[data-test='firstName']"
    LAST_NAME = "[data-test='lastName']"
    POSTAL_CODE = "[data-test='postalCode']"
    CONTINUE_BUTTON = "[data-test='continue']"

    # Шаг 2: обзор заказа
    SUMMARY_INFO = ".summary_info"
    PAYMENT_INFO = "[data-test='payment-info-value']"
    SHIPPING_INFO = "[data-test='shipping-info-value']"
    SUBTOTAL_LABEL = "[data-test='subtotal-label']"
    TAX_LABEL = "[data-test='tax-label']"
    TOTAL_LABEL = "[data-test='total-label']"
    FINISH_BUTTON = "[data-test='finish']"

    # Завершение
    COMPLETE_CONTAINER = ".checkout_complete_container"
    COMPLETE_HEADER = "[data-test='complete-header']"
    GENERATE_PDF_BUTTON = "[data-test='generate-pdf-order']"

    def __init__(self, page: Page, base_url: str = BASE_URL):
        super().__init__(page, base_url)

    def wait_ready(self):
        self.page.wait_for_selector(self.FIRST_NAME, state="visible")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Заполнить форму покупателя и перейти к обзору заказа."""
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)
        self.page.wait_for_selector(self.SUMMARY_INFO, state="visible")

    def get_summary(self) -> OrderSummary:
        """Считать информацию о платеже, доставке и налоге со страницы обзора."""
        return OrderSummary.from_labels(
            payment_info=self.get_text(self.PAYMENT_INFO),
            shipping_info=self.get_text(self.SHIPPING_INFO),
            subtotal_label=self.get_text(self.SUBTOTAL_LABEL),
            tax_label=self.get_text(self.TAX_LABEL),
            total_label=self.get_text(self.TOTAL_LABEL),
        )

    def finish(self) -> None:
        """Подтвердить платёж и перейти на страницу завершения заказа."""
        self.click(self.FINISH_BUTTON)
        self.page.wait_for_selector(self.COMPLETE_CONTAINER, state="visible")

    def complete_header(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    def save_receipt_pdf(self, path: str) -> str:
        """Скачать PDF-чек кнопкой "Generate PDF order" и сохранить по указанному пути."""
        with self.page.expect_download() as download_info:
            self.click(self.GENERATE_PDF_BUTTON)
        download_info.value.save_as(path)
        return path
