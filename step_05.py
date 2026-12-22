# Шаг 5. Обработка событий + задание (учёт скидки)
from nicegui import ui

name = ui.input('Наименование')
price = ui.number('Стоимость', value=1000)
quantity = ui.number('Количество', value=1)
discount = ui.number('Скидка, %', value=0, min=0, max=100)
result = ui.label('Итого: 0 руб.')

def calculate():
    total = (price.value or 0) * (quantity.value or 0)
    total *= (1 - (discount.value or 0) / 100)
    result.set_text(f'Итого: {total:.2f} руб.')

ui.button('Рассчитать', on_click=calculate)

ui.run()