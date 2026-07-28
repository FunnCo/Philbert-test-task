"""Экспорт данных покупки в xlsx."""

from typing import List

from openpyxl import Workbook
from openpyxl.styles import Font

from models import OrderSummary, Product


def save_order_to_xlsx(
    path: str,
    username: str,
    products: List[Product],
    removed: Product,
    summary: OrderSummary,
    receipt_path: str,
) -> str:
    """Сохранить данные покупки в xlsx: листы "Товары" и "Заказ"."""
    wb = Workbook()
    bold = Font(bold=True)

    # Лист с товарами, которые ушли в заказ
    ws_items = wb.active
    ws_items.title = "Товары"
    ws_items.append(["Название", "Описание", "Цена"])
    for cell in ws_items[1]:
        cell.font = bold
    for product in products:
        ws_items.append([product.name, product.description, product.price])
    ws_items.column_dimensions["A"].width = 35
    ws_items.column_dimensions["B"].width = 80
    ws_items.column_dimensions["C"].width = 10

    # Лист с данными заказа
    ws_order = wb.create_sheet("Заказ")
    rows = [
        ("Пользователь", username),
        ("Убран из заказа", str(removed)),
        ("Оплата", summary.payment_info),
        ("Доставка", summary.shipping_info),
        ("Стоимость товаров", summary.item_total),
        ("Налог", summary.tax),
        ("Итого", summary.total),
        ("PDF-чек", receipt_path),
    ]
    for row in rows:
        ws_order.append(row)
    for cell in ws_order["A"]:
        cell.font = bold
    ws_order.column_dimensions["A"].width = 25
    ws_order.column_dimensions["B"].width = 50

    wb.save(path)
    return path
