# Шаг 13. Многостраничное приложение (@ui.page + ui.navigate.to)
from nicegui import ui

@ui.page('/')
def main_page():
    ui.label('Главная страница').classes('text-2xl')
    ui.button('Перейти в каталог', on_click=lambda: ui.navigate.to('/catalog'))
    ui.button('О разработчике', on_click=lambda: ui.navigate.to('/about'))

@ui.page('/catalog')
def catalog_page():
    ui.label('Каталог товаров').classes('text-2xl')
    ui.button('На главную', on_click=lambda: ui.navigate.to('/'))

@ui.page('/about')
def about_page():
    ui.label('О разработчике').classes('text-2xl')
    ui.label('Студент СПО, группа ...')
    ui.button('На главную', on_click=lambda: ui.navigate.to('/'))

ui.run()