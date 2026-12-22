# Шаг 4. Поля ввода + задание (описание и флажок)
from nicegui import ui

name = ui.input('Наименование')
price = ui.number('Стоимость', min=0)
quantity = ui.number('Количество', min=1, value=1)
category = ui.select(
    ['Компьютеры', 'Мониторы', 'Аксессуары'],
    label='Категория', value='Компьютеры',
)
description = ui.textarea('Описание')
in_stock = ui.checkbox('Товар в наличии')

ui.run()