"""Точка входа: полный сценарий покупки на saucedemo.com через Playwright.

Сценарий:
1. Авторизация (логин/пароль берутся со страницы авторизации).
2. Считывание представленных товаров.
3. Добавление случайного количества товаров в корзину на сайте
   и сохранение их в программную корзину (структура Cart в коде).
4. Удаление одного случайного товара из программной корзины —
   корзина на сайте при этом не меняется.
5. Переход в корзину на сайте и удаление того же товара там.
6. Checkout: форма покупателя (John Smith, 100900), сохранение данных
   о платеже, доставке и налоге, подтверждение платежа.
7. Скачивание PDF-чека кнопкой "Generate PDF order".
8. Экспорт всех данных покупки в xlsx-файл.
"""

import os
import random

from playwright.sync_api import sync_playwright

from models import Cart
from export import save_order_to_xlsx
from pages import SauceDemoApp

RECEIPT_PATH = os.path.join("receipts", "receipt.pdf")
XLSX_PATH = os.path.join("receipts", "order.xlsx")


def main():
    with sync_playwright() as playwright:
        app = SauceDemoApp(playwright, headless=True)
        try:
            # 1. Авторизация: креды берём со страницы логина
            app.login.open()
            username, password = app.login.get_first_username(), app.login.get_password()
            app.login.login(username, password)
            app.inventory.wait_ready()
            print(f"Авторизация успешна: {username}\n")

            # 2. Считываем представленные товары
            products = app.inventory.get_products()
            print(f"Товаров на витрине: {len(products)}")
            for p in products:
                print(f"  - {p}")
            print()

            # 3. Добавляем случайное количество случайных товаров в корзину
            #    (минимум 2 — чтобы после удаления одного заказ не был пустым)
            cart = Cart()
            count = random.randint(2, len(products))
            chosen = random.sample(products, count)
            print(f"Добавляем в корзину {count} товар(а):")
            for product in chosen:
                app.inventory.add_to_cart(product)
                cart.add(product)
                print(f"  + {product}")
            print()
            print(f"Бейдж корзины на сайте: {app.inventory.cart_badge_count()}")
            print(f"Товаров в программной корзине: {len(cart)}\n")

            # 4. Убираем один случайный товар из программной корзины,
            #    НЕ трогая корзину на сайте
            removed = cart.remove_random()
            print(f"Убрали из программной корзины: {removed}")
            print(f"Осталось в программной корзине: {len(cart)}\n")

            # 5. Переходим в корзину на сайте и удаляем тот же товар там
            app.cart.open()
            print(f"Товаров в корзине на сайте: {app.cart.items_count()}")
            app.cart.remove_product(removed)
            print(f"Удалили из корзины на сайте: {removed}")
            print(f"Товаров в корзине на сайте теперь: {app.cart.items_count()}\n")

            # 6. Подтверждаем выбор и оформляем заказ
            app.cart.checkout()
            app.checkout.fill_customer_info("John", "Smith", "100900")

            # Сохраняем информацию о платеже, доставке и налоге
            summary = app.checkout.get_summary()
            print("Данные заказа:")
            print(summary)
            print()

            # Подтверждаем платёж
            app.checkout.finish()
            print(f"Заказ подтверждён: {app.checkout.complete_header()}")

            # 7. Скачиваем PDF-чек кнопкой "Generate PDF order"
            os.makedirs(os.path.dirname(RECEIPT_PATH), exist_ok=True)
            receipt = app.checkout.save_receipt_pdf(RECEIPT_PATH)
            print(f"PDF-чек скачан: {receipt}")

            # 8. Сохраняем все данные покупки в xlsx
            xlsx = save_order_to_xlsx(
                XLSX_PATH,
                username=username,
                products=cart.items,
                removed=removed,
                summary=summary,
                receipt_path=receipt,
            )
            print(f"Данные покупки сохранены в xlsx: {xlsx}")
        finally:
            app.close()


if __name__ == "__main__":
    main()
