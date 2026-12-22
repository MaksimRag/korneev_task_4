# Шаг 9. Добавление записей в таблицу с валидацией
from nicegui import ui

products = []
columns = [
    {'name': 'id', 'label': 'Код', 'field': 'id', 'sortable': True},
    {'name': 'name', 'label': 'Название', 'field': 'name', 'sortable': True},
    {'name': 'category', 'label': 'Категория', 'field': 'category', 'sortable': True},
    {'name': 'price', 'label': 'Цена', 'field': 'price', 'sortable': True},
    {'name': 'qty', 'label': 'Кол-во', 'field': 'qty', 'sortable': True},
]

table = ui.table(columns=columns, rows=products, row_key='id')

name = ui.input('Название')
category = ui.select(
    ['Компьютеры', 'Мониторы', 'Аксессуары'],
    label='Категория', value='Компьютеры',
)
price = ui.number('Стоимость', min=0)
qty = ui.number('Количество', min=1, value=1)

def add_product():
    if not (name.value or '').strip():
        ui.notify('Введите название', type='negative')
        return
    if price.value is None or price.value <= 0:
        ui.notify('Укажите стоимость', type='negative')
        return

    new_id = max((p['id'] for p in products), default=0) + 1
    products.append({
        'id': new_id,
        'name': name.value.strip(),
        'category': category.value,
        'price': price.value,
        'qty': int(qty.value or 1),
    })
    table.rows = products.copy()
    table.update()

    name.set_value('')
    price.set_value(None)
    qty.set_value(1)
    ui.notify('Товар добавлен', type='positive')

ui.button('Добавить', on_click=add_product)

ui.run()