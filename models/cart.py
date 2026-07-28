"""Модель программной корзины: зеркало выбранных товаров внутри кода."""

import random
from dataclasses import dataclass, field
from typing import List

from .product import Product


@dataclass
class Cart:
    """Программная корзина: зеркало выбранных товаров внутри кода."""

    _items: List[Product] = field(default_factory=list)

    @property
    def items(self) -> List[Product]:
        return list(self._items)

    def add(self, product: Product) -> None:
        self._items.append(product)

    def remove_random(self) -> Product:
        """Убрать случайный товар из программной корзины и вернуть его."""
        if not self._items:
            raise RuntimeError("Корзина пуста — нечего удалять")
        product = random.choice(self._items)
        self._items.remove(product)
        return product

    @property
    def total(self) -> float:
        return sum(p.price for p in self._items)

    def __len__(self) -> int:
        return len(self._items)

    def __str__(self) -> str:
        if not self._items:
            return "Корзина пуста"
        lines = [f"  - {p}" for p in self._items]
        return "Товары в корзине:\n" + "\n".join(lines) + f"\n  Итого: ${self.total:.2f}"
