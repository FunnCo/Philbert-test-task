"""Модель сводки заказа со страницы Checkout: Overview."""

from dataclasses import dataclass


@dataclass
class OrderSummary:
    """Сводка заказа со страницы Checkout: Overview."""

    payment_info: str    # способ оплаты, например "SauceCard #31337"
    shipping_info: str   # способ доставки
    item_total: float    # стоимость товаров
    tax: float           # налог
    total: float         # итоговая сумма

    @classmethod
    def from_labels(
        cls,
        payment_info: str,
        shipping_info: str,
        subtotal_label: str,
        tax_label: str,
        total_label: str,
    ) -> "OrderSummary":
        """Собрать сводку из текстовых лейблов страницы Checkout: Overview."""
        return cls(
            payment_info=payment_info,
            shipping_info=shipping_info,
            item_total=cls._parse_money(subtotal_label),
            tax=cls._parse_money(tax_label),
            total=cls._parse_money(total_label),
        )

    @staticmethod
    def _parse_money(label: str) -> float:
        """'Item total: $9.99' -> 9.99"""
        return float(label.split("$")[-1])

    def __str__(self) -> str:
        return (
            f"Оплата: {self.payment_info}\n"
            f"Доставка: {self.shipping_info}\n"
            f"Товары: ${self.item_total:.2f}\n"
            f"Налог: ${self.tax:.2f}\n"
            f"Итого: ${self.total:.2f}"
        )
