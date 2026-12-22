# Шаг 15. Итоговое приложение учёта товаров
from urllib.parse import quote
from nicegui import app, ui

app.add_static_files('/img', 'img')   # раздаём папку img/

PRODUCTS = [
    {'id': 1,  'name': 'Монитор 24"', 'category': 'Мониторы',   'price': 15000, 'qty': 5,  'img': 'image copy 6.png'},
    {'id': 2,  'name': 'Клавиатура',  'category': 'Аксессуары',  'price': 2500,  'qty': 20, 'img': 'image copy.png'},
    {'id': 3,  'name': 'Мышь',        'category': 'Аксессуары',  'price': 1500,  'qty': 30, 'img': 'image.png'},
    {'id': 4,  'name': 'Принтер',     'category': 'Компьютеры',  'price': 18000, 'qty': 3,  'img': 'image copy 7.png'},
    {'id': 5,  'name': 'Ноутбук',     'category': 'Компьютеры',  'price': 55000, 'qty': 7,  'img': 'image copy 9.png'},
    {'id': 6,  'name': 'Наушники',    'category': 'Аксессуары',  'price': 3500,  'qty': 15, 'img': 'image copy 2.png'},
    {'id': 7,  'name': 'Сканер',      'category': 'Компьютеры',  'price': 9000,  'qty': 4,  'img': 'image copy 5.png'},
    {'id': 8,  'name': 'Веб-камера',  'category': 'Аксессуары',  'price': 4200,  'qty': 9,  'img': 'image copy 3.png'},
    {'id': 9,  'name': 'Колонки',     'category': 'Аксессуары',  'price': 6000,  'qty': 8,  'img': 'image copy 4.png'},
    {'id': 10, 'name': 'Проектор',    'category': 'Мониторы',    'price': 32000, 'qty': 2,  'img': 'image copy 8.png'},
]
CATEGORIES = ['Компьютеры', 'Мониторы', 'Аксессуары']
COLUMNS = [
    {'name': 'id',       'label': 'Код',       'field': 'id',       'sortable': True},
    {'name': 'name',     'label': 'Название',  'field': 'name',     'sortable': True},
    {'name': 'category', 'label': 'Категория', 'field': 'category', 'sortable': True},
    {'name': 'price',    'label': 'Цена',      'field': 'price',    'sortable': True},
    {'name': 'qty',      'label': 'Кол-во',    'field': 'qty',      'sortable': True},
]

def nav():
    # тема задаётся ВНУТРИ страницы — иначе конфликт с @ui.page
    ui.colors(primary='#1565C0')
    with ui.row().classes('w-full items-center gap-4 bg-blue-50 p-2'):
        ui.button('Главная',        on_click=lambda: ui.navigate.to('/'))
        ui.button('Каталог',        on_click=lambda: ui.navigate.to('/catalog'))
        ui.button('О разработчике', on_click=lambda: ui.navigate.to('/about'))

# ---------- ГЛАВНАЯ ----------
@ui.page('/')
def main_page():
    nav()
    ui.label('Учёт товаров').classes('text-3xl font-bold')
    ui.label(f'Всего товаров: {len(PRODUCTS)}').classes('text-lg')
    total = sum(p['price'] * p['qty'] for p in PRODUCTS)
    ui.label(f'Итоговая стоимость склада: {total:,} руб.').classes('text-lg text-green-700')

# ---------- КАТАЛОГ ----------
@ui.page('/catalog')
def catalog_page():
    nav()
    ui.label('Каталог товаров').classes('text-2xl font-bold')

    edit_id = {'value': None}

    with ui.card().classes('w-full'):
        ui.label('Карточка товара').classes('text-xl')
        with ui.row().classes('w-full items-end gap-4'):
            name_in  = ui.input('Название').classes('w-64')
            cat_in   = ui.select(CATEGORIES, label='Категория', value=CATEGORIES[0]).classes('w-48')
            price_in = ui.number('Цена', min=0, step=100).classes('w-40')
            qty_in   = ui.number('Количество', min=1, value=1).classes('w-40')
        with ui.row().classes('gap-4'):
            save_btn   = ui.button('Добавить', icon='add', on_click=lambda: save_product())
            cancel_btn = ui.button('Отмена', on_click=lambda: reset_form())
            cancel_btn.set_visibility(False)

    with ui.row().classes('w-full items-end gap-4'):
        search_in = ui.input('Поиск', on_change=lambda: refresh_table())
        filter_in = ui.select(
            ['Все'] + CATEGORIES, value='Все', label='Фильтр',
            on_change=lambda: refresh_table(),
        ).classes('w-48')
        sort_in = ui.select(
            ['По цене ↑', 'По цене ↓', 'По названию', 'По количеству ↓'],
            value='По цене ↑', label='Сортировка',
            on_change=lambda: refresh_table(),
        ).classes('w-48')

    table = ui.table(
        columns=COLUMNS, rows=[], row_key='id',
        selection='single', pagination=5,
    ).classes('w-full')
    total_label = ui.label('').classes('text-lg text-green-700')

    with ui.dialog() as confirm_dialog, ui.card():
        ui.label('Удалить выбранный товар?')
        with ui.row():
            ui.button('Удалить', color='red', on_click=lambda: do_delete())
            ui.button('Отмена', on_click=confirm_dialog.close)

    with ui.row().classes('gap-4'):
        ui.button('Удалить', icon='delete', color='red', on_click=lambda: ask_delete())
        ui.button('Редактировать', icon='edit', on_click=lambda: load_for_edit())

    # --- сначала определяем функции, потом создаём карточки ---
    def visible_products():
        q = (search_in.value or '').lower().strip()
        rows = [
            p for p in PRODUCTS
            if (q in p['name'].lower() or q in p['category'].lower())
            and (filter_in.value == 'Все' or p['category'] == filter_in.value)
        ]
        mode = sort_in.value
        if mode == 'По цене ↑':
            rows.sort(key=lambda p: p['price'])
        elif mode == 'По цене ↓':
            rows.sort(key=lambda p: p['price'], reverse=True)
        elif mode == 'По названию':
            rows.sort(key=lambda p: p['name'].lower())
        elif mode == 'По количеству ↓':
            rows.sort(key=lambda p: p['qty'], reverse=True)
        return rows

    def refresh_table():
        rows = visible_products()
        table.rows = [dict(r) for r in rows]
        table.update()
        total = sum(r['price'] * r['qty'] for r in rows)
        total_label.set_text(
            f'Позиций: {len(rows)}  |  Итоговая стоимость: {total:,} руб.'
        )
        cards.refresh()

    def reset_form():
        edit_id['value'] = None
        name_in.set_value('')
        price_in.set_value(None)
        qty_in.set_value(1)
        cat_in.set_value(CATEGORIES[0])
        save_btn.set_text('Добавить')
        save_btn.props('icon=add')
        cancel_btn.set_visibility(False)

    def load_for_edit():
        if not table.selected:
            ui.notify('Выберите товар', type='warning')
            return
        p = table.selected[0]
        edit_id['value'] = p['id']
        name_in.set_value(p['name'])
        cat_in.set_value(p['category'])
        price_in.set_value(p['price'])
        qty_in.set_value(p['qty'])
        save_btn.set_text('Сохранить')
        save_btn.props('icon=save')
        cancel_btn.set_visibility(True)

    def save_product():
        nm = (name_in.value or '').strip()
        if not nm:
            ui.notify('Введите название', type='negative')
            return
        if price_in.value is None or price_in.value <= 0:
            ui.notify('Укажите цену > 0', type='negative')
            return
        if qty_in.value is None or qty_in.value < 1:
            ui.notify('Количество ≥ 1', type='negative')
            return

        if edit_id['value'] is not None:
            for p in PRODUCTS:
                if p['id'] == edit_id['value']:
                    p['name'] = nm
                    p['category'] = cat_in.value
                    p['price'] = price_in.value
                    p['qty'] = int(qty_in.value)
                    break
            ui.notify('Товар обновлён', type='positive')
        else:
            new_id = max((p['id'] for p in PRODUCTS), default=0) + 1
            PRODUCTS.append({
                'id': new_id, 'name': nm, 'category': cat_in.value,
                'price': price_in.value, 'qty': int(qty_in.value),
                'img': 'image.png',
            })
            ui.notify('Товар добавлен', type='positive')

        reset_form()
        refresh_table()

    def ask_delete():
        if not table.selected:
            ui.notify('Выберите товар', type='warning')
            return
        confirm_dialog.open()

    def do_delete():
        sid = table.selected[0]['id']
        for p in PRODUCTS:
            if p['id'] == sid:
                PRODUCTS.remove(p)
                break
        table.selected.clear()
        confirm_dialog.close()
        ui.notify('Товар удалён', type='positive')
        refresh_table()

    @ui.refreshable
    def cards():
        with ui.row().classes('w-full flex-wrap gap-4'):
            for p in visible_products():
                with ui.card().classes('w-56'):
                    ui.image(f"/img/{quote(p['img'])}").classes('w-48 h-32 object-contain')
                    ui.label(p['name']).classes('text-lg font-bold')
                    ui.label(p['category']).classes('text-grey-600')
                    ui.label(f"{p['price']:,} руб.").classes('text-green-700')
                    ui.label(f"В наличии: {p['qty']} шт.").classes('text-sm')

    cards()
    refresh_table()

# ---------- О РАЗРАБОТЧИКЕ ----------
@ui.page('/about')
def about_page():
    nav()
    ui.label('О разработчике').classes('text-2xl font-bold')
    ui.label('Практическая работа по NiceGUI. Студент: ФИО, группа ...')
    ui.label('Вариант: Магазин электроники')

ui.run()