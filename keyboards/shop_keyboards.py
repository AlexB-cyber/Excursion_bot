from aiogram import Bot, Dispatcher
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from mako.pygen import adjust_whitespace
from sqlalchemy import func, select
from sqlalchemy.sql.functions import array_agg

from databases.database3 import async_session, Products, ProductTypes

token = "7935129176:AAFFsC7tRtBry40kOr9LZjuE-oYqrT3HS20"

bot = Bot(token=token)
dp = Dispatcher()


def get_shopping_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard = [
            [InlineKeyboardButton(text="Перейти в каталог", callback_data=f"choose_category"),
             InlineKeyboardButton(text="Перейти в корзину", callback_data="open_cart")]
        ],
    )

def get_category_keyboard():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="Одежда", callback_data="catalog:1:0"),
                InlineKeyboardButton(text="Сувениры", callback_data="catalog:2:0"),
                InlineKeyboardButton(text="Наклейки", callback_data="catalog:3:0"),
                InlineKeyboardButton(text="Открытки", callback_data="catalog:4:0"),
                InlineKeyboardButton(text="Украшения", callback_data="catalog:5:0")
    )
    builder.adjust(1)
    return builder.as_markup()

async def get_product_keyboard(size_list, name, page_num, type_id, amount, counter):
    builder = InlineKeyboardBuilder()
    if size_list != [None]:
        for i in size_list:
            async with async_session() as session:
                result = await session.execute(select(Products.id).where(Products.name == name, Products.size == str(i)))
                product_id = result.scalar()
                builder.row(InlineKeyboardButton(text=f"{i}", callback_data=f"add_to_cart:{product_id}:{amount}"))
                builder.adjust(2)
    else:
        async with async_session() as session:
            result = await session.execute(select(Products.id).where(Products.name == name))
            product_id = result.scalar()
        builder.row(InlineKeyboardButton(text="Добавить в корзину", callback_data=f"add_to_cart:{product_id}:{amount}"))
        builder.adjust(1, 2)

    if int(page_num) == 0:
        builder.row(InlineKeyboardButton(text="Далее", callback_data=f"catalog:{type_id}:{int(page_num) + 1}"))
    elif int(page_num) == counter - 1:
        builder.row(InlineKeyboardButton(text="Назад", callback_data=f"catalog:{type_id}:{int(page_num) - 1}"))
    else:
        builder.row(InlineKeyboardButton(text="Назад", callback_data=f"catalog:{type_id}:{int(page_num) - 1}"),
                    InlineKeyboardButton(text="Далее", callback_data=f"catalog:{type_id}:{int(page_num) + 1}"))
    builder.row(InlineKeyboardButton(text="Назад к выбору категорий", callback_data="choose_category"))
    return builder.as_markup()

def get_shopping_choice_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Да", callback_data="create_cart"),
             InlineKeyboardButton(text="Нет", callback_data="back")]
        ],
    )

def get_activities_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Посмотреть корзину", callback_data="open_cart")],
            [InlineKeyboardButton(text="Мои заказы", callback_data="orders")],
            [InlineKeyboardButton(text="Удалить аккаунт", callback_data="delete_account")],
            [InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_menu")]
        ]
    )

def get_deleting_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Удалить аккаунт", callback_data="deleting:accept")],
            [InlineKeyboardButton(text="Отменить", callback_data="deleting:canceling")]
        ]
    )

def get_adding_keyboard():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="Перейти в каталог", callback_data=f"choose_category"),
                InlineKeyboardButton(text="Перейти в корзину", callback_data=f"open_cart"))
    builder.adjust(1,1)
    return builder.as_markup()

def get_restart_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Перезапустить")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

def get_cart_activities_keyboard(total_price):
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=f"Оплатить {total_price}₽ сейчас",
                             callback_data=f"create_order:{total_price}"),
        InlineKeyboardButton(text="Очистить корзину", callback_data="clear_cart"),
        InlineKeyboardButton(text="Перейти в каталог", callback_data="catalog:1"),
        InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu")
    )
    builder.adjust(1, 1, 1, 1)
    return builder.as_markup()

def get_order_keyboard(order_id):
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="Отменить заказ", callback_data=f"cancel_order:{order_id}"),
                InlineKeyboardButton(text="Мои заказы", callback_data="show_user_orders"))
    builder.adjust(1, 1)
    return builder.as_markup()

def amount_keyboard(amount, product_id):
    builder = InlineKeyboardBuilder()
    if amount == 1:
        builder.row(InlineKeyboardButton(text="+", callback_data=f"add_to_cart:{product_id}:{int(amount) + 1}"),
                    InlineKeyboardButton(text="Готово", callback_data=f"confirm_adding:{product_id}:{amount}"))
        builder.adjust(1)
    else:
        builder.row(InlineKeyboardButton(text="+", callback_data=f"add_to_cart:{product_id}:{int(amount) + 1}"),
                    InlineKeyboardButton(text="-", callback_data=f"add_to_cart:{product_id}:{int(amount) - 1}"),
                    InlineKeyboardButton(text="Готово", callback_data=f"confirm_adding:{product_id}:{amount}"))
        builder.adjust(2, 1)
    return builder.as_markup()

def get_cart_keyboard(total_price):
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=f"Оплатить {total_price}₽ сейчас", callback_data=f"create_order:{total_price}"),
        InlineKeyboardButton(text="Очистить корзину", callback_data="clear_cart"),
        InlineKeyboardButton(text="Перейти в каталог", callback_data=f"catalog:1"),
        InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu"))
    builder.adjust(1, 1, 1, 1)
    return builder.as_markup()

def get_empty_cart_keyboard():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="Перейти в каталог", callback_data=f"choose_category"),
                InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu"))
    return builder.as_markup()