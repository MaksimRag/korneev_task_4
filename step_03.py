# Шаг 3. Размещение элементов + задание (две карточки горизонтально)
from nicegui import ui

with ui.column():
    ui.label('Панель управления')
    with ui.row():
        ui.button('Добавить')
        ui.button('Изменить')
        ui.button('Удалить', color='red')
    with ui.row():
        with ui.card():
            ui.label('Товар 1')
            ui.label('Монитор — 15000 руб.')
        with ui.card():
            ui.label('Товар 2')
            ui.label('Клавиатура — 2500 руб.')

ui.run()