# Шаг 12. @ui.refreshable + поиск, фильтр категории, сортировка
from nicegui import ui

products = [
    {'name': 'Монитор', 'category': 'Мониторы', 'price': 15000},
    {'name': 'Клавиатура', 'category': 'Аксессуары', 'price': 2500},
    {'name': 'Мышь', 'category': 'Аксессуары', 'price': 1500},
    {'name': 'Ноутбук', 'category': 'Компьютеры', 'price': 55000},
    {'name': 'Принтер', 'category': 'Компьютеры', 'price': 18000},
    {'name': 'Сканер', 'category': 'Компьютеры', 'price': 9000},
]

@ui.refreshable
def catalog():
    items = [
        p for p in products
        if (search.value or '').lower() in p['name'].lower()
        and (category.value == 'Все' or p['category'] == category.value)
    ]
    items.sort(key=lambda p: p['price'], reverse=sort_desc.value)
    with ui.row().classes('w-full flex-wrap gap-4'):
        if not items:
            ui.label('Ничего не найдено').classes('text-red-600')
            return
        for p in items:
            with ui.card().classes('w-56'):
                ui.label(p['name']).classes('text-lg font-bold')
                ui.label(p['category']).classes('text-grey-600')
                ui.label(f"{p['price']} руб.")

search = ui.input('Поиск', on_change=lambda: catalog.refresh())
category = ui.select(
    ['Все', 'Компьютеры', 'Мониторы', 'Аксессуары'],
    value='Все', label='Категория',
    on_change=lambda: catalog.refresh(),
)
sort_desc = ui.switch('По убыванию цены', on_change=lambda: catalog.refresh())
catalog()

ui.run()