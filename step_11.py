# Шаг 11. Каталог карточек (6 шт.) с картинками из img/
from urllib.parse import quote
from nicegui import app, ui

app.add_static_files('/img', 'img')   # раздаём папку img/ по URL /img/...

products = [
    {'name': 'Монитор',    'price': 15000, 'qty': 5,  'img': 'image copy 6.png'},
    {'name': 'Клавиатура', 'price': 2500,  'qty': 20, 'img': 'image copy.png'},
    {'name': 'Мышь',       'price': 1500,  'qty': 30, 'img': 'image.png'},
    {'name': 'Ноутбук',    'price': 55000, 'qty': 7,  'img': 'image copy 9.png'},
    {'name': 'Принтер',    'price': 18000, 'qty': 3,  'img': 'image copy 7.png'},
    {'name': 'Наушники',   'price': 3500,  'qty': 15, 'img': 'image copy 2.png'},
]

with ui.row().classes('w-full flex-wrap gap-4'):
    for product in products:
        with ui.card().classes('w-56'):
            ui.image(f"/img/{quote(product['img'])}").classes('w-48 h-32 object-contain')
            ui.label(product['name']).classes('text-xl font-bold')
            ui.label(f"{product['price']} руб.")
            ui.label(f"В наличии: {product['qty']} шт.").classes('text-grey-600')
            ui.button(
                'Подробнее',
                on_click=lambda p=product: ui.notify(
                    f"{p['name']} — {p['price']} руб., {p['qty']} шт."
                ),
            )

ui.run()