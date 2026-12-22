# Шаг 8. Поиск и сортировка (полная версия с таблицей из шага 7)
from nicegui import ui

products = [
    {'id': 1, 'name': 'Монитор', 'category': 'Мониторы', 'price': 15000, 'qty': 5},
    {'id': 2, 'name': 'Клавиатура', 'category': 'Аксессуары', 'price': 2500, 'qty': 20},
    {'id': 3, 'name': 'Мышь', 'category': 'Аксессуары', 'price': 1500, 'qty': 30},
    {'id': 4, 'name': 'Принтер', 'category': 'Компьютеры', 'price': 18000, 'qty': 3},
    {'id': 5, 'name': 'Ноутбук', 'category': 'Компьютеры', 'price': 55000, 'qty': 7},
    {'id': 6, 'name': 'Сканер', 'category': 'Компьютеры', 'price': 9000, 'qty': 4},
    {'id': 7, 'name': 'Наушники', 'category': 'Аксессуары', 'price': 3500, 'qty': 15},
    {'id': 8, 'name': 'Веб-камера', 'category': 'Аксессуары', 'price': 4200, 'qty': 9},
    {'id': 9, 'name': 'Колонки', 'category': 'Аксессуары', 'price': 6000, 'qty': 8},
    {'id': 10, 'name': 'Проектор', 'category': 'Мониторы', 'price': 32000, 'qty': 2},
]

columns = [
    {'name': 'id', 'label': 'Код', 'field': 'id', 'sortable': True},
    {'name': 'name', 'label': 'Название', 'field': 'name', 'sortable': True},
    {'name': 'category', 'label': 'Категория', 'field': 'category', 'sortable': True},
    {'name': 'price', 'label': 'Цена', 'field': 'price', 'sortable': True},
    {'name': 'qty', 'label': 'Кол-во', 'field': 'qty', 'sortable': True},
]

table = ui.table(columns=columns, rows=products, row_key='id', pagination=5)
ui.input('Поиск').bind_value_to(table, 'filter')

ui.run()