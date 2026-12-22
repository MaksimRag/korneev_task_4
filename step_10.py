# Шаг 10. Удаление с подтверждением + диалог просмотра
from nicegui import ui

products = []
columns = [
    {'name': 'id', 'label': 'Код', 'field': 'id', 'sortable': True},
    {'name': 'name', 'label': 'Название', 'field': 'name', 'sortable': True},
    {'name': 'category', 'label': 'Категория', 'field': 'category', 'sortable': True},
    {'name': 'price', 'label': 'Цена', 'field': 'price', 'sortable': True},
    {'name': 'qty', 'label': 'Кол-во', 'field': 'qty', 'sortable': True},
]

table = ui.table(columns=columns, rows=products, row_key='id', selection='single')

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

def delete_product():
    if not table.selected:
        ui.notify('Выберите товар')
        return
    selected_id = table.selected[0]['id']
    for product in products:
        if product['id'] == selected_id:
            products.remove(product)
            break
    table.selected.clear()
    table.rows = products.copy()
    table.update()
    dialog.close()
    ui.notify('Товар удалён')

def show_details():
    if not table.selected:
        ui.notify('Выберите товар')
        return
    p = table.selected[0]
    info_label.set_text(
        f"{p['name']}\nКатегория: {p['category']}\n"
        f"Цена: {p['price']} руб.\nКол-во: {p['qty']} шт."
    )
    info_dialog.open()

ui.button('Добавить', on_click=add_product)

with ui.dialog() as dialog, ui.card():
    ui.label('Удалить выбранный товар?')
    with ui.row():
        ui.button('Удалить', on_click=delete_product, color='red')
        ui.button('Отмена', on_click=dialog.close)

ui.button('Удалить товар', on_click=dialog.open)
ui.button('Подробнее', on_click=show_details)

with ui.dialog() as info_dialog, ui.card():
    info_label = ui.label('')
    ui.button('Закрыть', on_click=info_dialog.close)

ui.run()