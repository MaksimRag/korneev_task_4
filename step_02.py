# Шаг 2. Первое приложение
# Запуск: python step02_first_app.py
from nicegui import ui

ui.label('Моё первое приложение')
ui.button('Нажми меня', on_click=lambda: ui.notify('Привет!'))

ui.run()