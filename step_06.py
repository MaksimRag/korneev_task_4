# Шаг 6. Автоматическое обновление (on_change) + скидка
from nicegui import ui

def calculate():
    total = (price.value or 0) * (quantity.value or 0)
    total *= (1 - (discount.value or 0) / 100)
    result.set_text(f'Итого: {total:.2f} руб.')

price = ui.number('Стоимость', value=1000, on_change=calculate)
quantity = ui.number('Количество', value=1, on_change=calculate)
discount = ui.number('Скидка, %', value=0, min=0, max=100, on_change=calculate)
result = ui.label('')
calculate()

ui.run()