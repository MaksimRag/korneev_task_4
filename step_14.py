# Шаг 14. Оформление: ui.colors, classes, style, иконки
from nicegui import ui

ui.colors(primary='#1565C0')
ui.label('Каталог товаров').classes('text-3xl font-bold')

with ui.card().classes('w-64 p-4'):
    ui.label('Информация').classes('text-xl')
    ui.label('Товар в наличии').classes('text-green-600')
    ui.label('Товар отсутствует').classes('text-red-600')

ui.button('Удалить', color='red')
ui.button('Добавить', icon='add')

ui.label('Заголовок через style').style('font-size: 24px; color: blue;')

ui.run()