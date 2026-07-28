"""Модель товара с витрины saucedemo.com."""

from dataclasses import dataclass


@dataclass
class Product:
    """Товар с витрины saucedemo.com."""

    name: str
    description: str
    price: float
    button_id: str  # data-test кнопки "Add to cart" на сайте

    @property
    def remove_button_id(self) -> str:
        """data-test кнопки "Remove" для этого товара на сайте."""
        return self.button_id.replace("add-to-cart-", "remove-")

    def __str__(self) -> str:
        return f"{self.name} (${self.price:.2f})"
