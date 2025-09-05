from pydoc import describe

from aiofiles.os import replace
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command
from aiogram.types import (Message, InlineKeyboardMarkup,
                           InlineKeyboardButton, CallbackQuery, FSInputFile, InputMediaPhoto)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy import select, delete, func, distinct, update
from sqlalchemy.dialects.mysql import insert
from sqlalchemy.orm import selectinload
from sqlalchemy.sql.functions import array_agg
from sqlalchemy.testing.util import total_size
from sqlalchemy.util import await_only

import keyboards.eng_shop_keyboards
from databases.database3 import (async_session, Cart, Images, Products, Users, Orders, ProductTypes)
from keyboards.shop_keyboards import get_shopping_keyboard, get_deleting_keyboard, \
    get_activities_keyboard, get_restart_keyboard, get_adding_keyboard, get_order_keyboard, get_category_keyboard, \
    get_product_keyboard, amount_keyboard

from keyboards.eng_shop_keyboards import get_shopping_keyboard, get_deleting_keyboard, \
    get_activities_keyboard, get_restart_keyboard, get_adding_keyboard, get_order_keyboard, get_category_keyboard, \
    get_product_keyboard

token = "7935129176:AAFFsC7tRtBry40kOr9LZjuE-oYqrT3HS20"

bot = Bot(token=token)
dp = Dispatcher()

async def get_language(message_or_callback):
    tg_id = message_or_callback.from_user.id
    async with async_session() as session:
        english = await session.execute(select(Users.english_tour).where(Users.tg_id == tg_id))
        english = english.scalar()
    if english:
        from keyboards import eng_shop_keyboards as keyboard
        from databases.database3 import Products_eng as Products
    else:
        from keyboards import shop_keyboards as keyboard
        from databases.database3 import Products as Products
    return english, keyboard, Products

shop_router = Router()

@shop_router.message(F.text == "Магазин сувениров")
async def welcome_shop_message(message: Message):
    await message.answer("Добро пожаловать в магазин тематических сувениров!", reply_markup=keyboards.shop_keyboards.get_shopping_keyboard())

@shop_router.message(F.text == "Souvenirs` shop")
async def welcome_shop_message(message: Message):
    await message.answer("Welcome to the souvenir shop!", reply_markup=keyboards.eng_shop_keyboards.get_shopping_keyboard())

@shop_router.callback_query(F.data.startswith("shop"))
async def show_shop(callback_query : CallbackQuery):
    english, keyboard, Products = await get_language(callback_query)
    if english:
        await callback_query.message.edit_caption(
            caption="Welcome to the souvenir shop!",
            reply_markup=keyboards.eng_shop_keyboards.get_shopping_keyboard()
        )
    else:
        await callback_query.message.edit_caption(
            caption="Добро пожаловать в магазин тематических сувениров!",
            reply_markup=keyboards.shop_keyboards.get_shopping_keyboard()
        )

@shop_router.callback_query(F.data.startswith("choose_category"))
async def show_category_choice(callback_query : CallbackQuery):
    english, keyboard, Products = await get_language(callback_query)
    if english:
        await callback_query.message.edit_text(text="Choose a category:")
    else:
        await callback_query.message.edit_text(text="Выберите категорию товаров:")
    await callback_query.message.edit_reply_markup(reply_markup=keyboard.get_category_keyboard())
    await callback_query.answer()

@shop_router.callback_query(F.data.startswith("catalog"))
async def show_catalog_page(callback_query : CallbackQuery):
    _, category, page_num = callback_query.data.split(":")
    amount = 1
    english, keyboard, Products = await get_language(callback_query)
    async with async_session() as session:
        result = await session.execute(select(ProductTypes.id).where(ProductTypes.name == category))
        type_id = result.scalar()
        result = await session.execute(
            select(
                Products.name,
                Products.description,
                Products.price,
                Images.name,
                array_agg(Products.size)
            ).where(
                Products.type_id == type_id
            ).group_by(
                Products.name,
                Products.description,
                Products.price,
                Images.name
            )
            .join(
                Images, Images.id == Products.photo_id
        ))

        product_properties = result.all()
        counter = len(product_properties)
        product_properties = product_properties[int(page_num)]
        (name, description, price, photo_name, size_list) = product_properties

        if english:
            product_media = InputMediaPhoto(
                caption=f"{name} \n\n{description}\n\nPrice: {price}₽ ({price/100}$)",
                media = FSInputFile(f"img/products/{photo_name}")
            )
            keyboard = await keyboards.eng_shop_keyboards.get_product_keyboard(size_list, name, page_num, category, amount, counter)
            print(size_list, name, page_num, category, amount, counter)
        else:
            product_media = InputMediaPhoto(
                caption=f"{name} \n\n{description}\n\nЦена: {price}₽",
                media=FSInputFile(f"img/products/{photo_name}")
            )
            keyboard = await keyboards.shop_keyboards.get_product_keyboard(size_list, name, page_num, category, amount,
                                                                         counter)
        await callback_query.message.edit_media(media=product_media)

        await callback_query.message.edit_reply_markup(reply_markup=keyboard)
        await callback_query.answer()

@shop_router.callback_query(F.data.startswith("add_to_cart"))
async def add_to_cart(callback_query: CallbackQuery):
    _, product_id, amount = callback_query.data.split(":")
    english, keyboard, Products = await get_language(callback_query)
    async with async_session() as session:
        name = await session.execute(select(Products.name, Products.size).where(Products.id == int(product_id)))
        properties = name.all()
        properties = properties[0]
        (name, size) = properties
    if english:
        caption=f"{name} {size}\n\n\n\nAmount: {amount}"
        keyboard = keyboards.eng_shop_keyboards.amount_keyboard(amount, product_id)
    else:
        caption=f"{name} \n\n\n\nКол-во {amount} шт."
        keyboard = amount_keyboard(amount, product_id)
    await callback_query.message.edit_caption(caption=caption)
    await callback_query.message.edit_reply_markup(reply_markup=keyboard)
    await callback_query.answer()

@shop_router.callback_query(F.data.startswith("confirm_adding"))
async def confirm_adding(callback_query : CallbackQuery):
    _, product_id, amount = callback_query.data.split(":")
    async with async_session() as session:
        name = await session.execute(select(Products.name, Products.size, Products.price).where(Products.id == int(product_id)))
        product_properties = name.all()
        product_properties = product_properties[0]
        (name, size, price) = product_properties
    tg_id = callback_query.from_user.id
    user_id_query = select(Users.id).where(Users.tg_id == tg_id)
    if size:
        product_id_query = select(Products.id).where(Products.name == name and Products.size == size)
    else:
        product_id_query = select(Products.id).where(Products.name == name)
    async with async_session() as session:
        result = await session.execute(user_id_query)
        user_id = result.scalar()
        result = await session.execute(product_id_query)
        product_id = result.scalar()
        cart_item = {
            "user_id": user_id,
            "product_id": int(product_id),
            "amount": int(amount),
            "total_price": int(amount) * int(price)
        }
        query = insert(Cart).values(cart_item)
        await session.execute(query)
        await session.commit()
        await callback_query.answer(f"{name} добавлен(a) в корзину!", show_alert=False)
        await callback_query.message.edit_caption(text="Что дальше?", reply_markup=get_adding_keyboard())
        await callback_query.answer()
#
# @shop_router.callback_query(F.data.startswith("open_cart"))
# async def show_cart(callback_query : CallbackQuery):
#     builder = InlineKeyboardBuilder()
#     tg_id = callback_query.from_user.id
#     user_id_query = select(Users.id).where(Users.tg_id == tg_id)
#     caption = f""
#     async with async_session() as session:
#         result = await session.execute(user_id_query)
#         user_id = result.scalar()
#         query = select(array_agg(Cart.product_id), array_agg(Cart.amount), array_agg(Cart.total_price), func.sum(Cart.total_price)).where(Cart.user_id == user_id, Cart.ordered == False)
#         result = await session.execute(query)
#         result = result.all()
#         result = result[0]
#         print(result)
#
#         (product_id_list,
#         amount_list,
#         product_total_price_list,
#         total_price
#         ) = result
#
#         if product_id_list:
#             caption += "У Вас в корзине: \n\n"
#             length = len(product_id_list)
#
#             for i in range(0, length):
#                 product_id = product_id_list[i]
#                 amount = amount_list[i]
#                 product_total_price = product_total_price_list[i]
#                 result = await session.execute(select(Products.name).where(Products.id == product_id))
#                 name = result.scalar()
#                 caption += f"{i+1}. {name} {amount} штук ⟶ {product_total_price}₽ \n"
#             caption += f"\nИтого: {total_price}₽"
#             builder.row(InlineKeyboardButton(text=f"Оплатить {total_price}₽ сейчас", callback_data=f"create_order:{total_price}"),
#                         InlineKeyboardButton(text="Очистить корзину", callback_data="clear_cart"),
#                         InlineKeyboardButton(text="Перейти в каталог", callback_data=f"catalog:1"),
#                         InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu"))
#             builder.adjust(1,1,1,1)
#             keyboard = builder.as_markup()
#         else:
#             caption += "Ваша корзина пуста, перейдите в каталог и выберите себе что-нибудь по душе"
#             builder.row(InlineKeyboardButton(text="Перейти в каталог", callback_data=f"catalog:1"),
#                         InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu"))
#             keyboard = builder.as_markup()
#
#         cart_media = InputMediaPhoto(
#             media = FSInputFile("img/cart.png"),
#             caption=caption
#         )
#     await callback_query.message.edit_media(cart_media, reply_markup=keyboard)
#     await callback_query.answer()

@shop_router.callback_query(F.data.startswith("clear_cart"))
async def clear_cart(callback_query : CallbackQuery):
    tg_id = callback_query.from_user.id
    async with async_session() as session:
        result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
        user_id = result.scalar()
        query = delete(Cart).where(Cart.user_id == user_id)
        await session.execute(query)
        await session.commit()
    await show_cart(callback_query)

@shop_router.callback_query(F.data.startswith("show_order"))
async def show_newest_user_order(callback_query : CallbackQuery):
    _, order_id = callback_query.data.split(":")
    caption = f"Заказ №{order_id} \n"
    order_id = int(order_id)
    async with async_session() as session:
        result = await session.execute(select(Orders.carts).where(Orders.id == order_id))
        cart = result.scalar()
        print(cart)
        cart_list = cart.split("!")
        for elements in cart_list:
            elements = int(elements)
            result = await session.execute(select(Cart.product_id, Cart.amount, Cart.total_price).where(Cart.id == elements))
            product_properties = result.all()
            product_properties = product_properties[0]
            (product_id, amount, product_price) = product_properties
            result = await session.execute(select(Products.name).where(Products.id == product_id))
            name = result.scalar()
            caption += f"{cart_list.index(str(elements)) + 1}. {name} {amount} шт. ⟶ {product_price}₽ \n"
    await callback_query.message.edit_caption(caption=caption)
    await callback_query.message.edit_reply_markup(reply_markup=get_order_keyboard(order_id))
    await callback_query.answer()

@shop_router.message(Command("profile"))
async def show_profile(message_or_callback: Message):
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="Удалить аккаунт", callback_data="delete_account"),
                InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu"),
                InlineKeyboardButton(text="Перейти в корзину", callback_data="open_cart"),
                InlineKeyboardButton(text="Настройки аккаунта", callback_data="account_settings"))
    builder.adjust(1, 1, 1, 1)
    keyboard = builder.as_markup()
    async with async_session() as session:
        result = await session.execute(
            select(Users.id, Users.fullname, Users.username, Users.landmarks_done, Users.buildings_done))
        result = result.all()
        user_info = result[0]
        (user_id, fullname, username, landmarks_status, buildings_status) = user_info
        result = await session.execute(select(func.count(Cart.id)).where(Users.id == user_id))
        product_amount = result.scalar()
        print(product_amount)
        caption = f"{fullname}, добро пожаловать в ваш профиль! \n\nВаш id: {user_id}\nВаш никнейм: @{username}\n\nАктивности острова:\n\n"
        if landmarks_status:
            caption += "Прогулка: завершена"
        else:
            caption += "Прогулка: не завершена"
        if buildings_status >= 8:
            caption += "\nЭкскурсия по зданиям + викторина: пройдена"
        else:
            caption += "\nЭкскурсия по зданиям + викторина: не пройдена"
        if product_amount != 0:
            caption += f"\n\nСейчас у вас в корзине {product_amount} товар(ов)"
        else:
            caption += f"\n\nВаша корзина пуста"
    if isinstance(message_or_callback, Message):
        await message_or_callback.answer_photo(FSInputFile("img/logo.png"), caption,
                                   reply_markup=keyboard)
    else:
        await message_or_callback.message.edit_caption(caption)
        await message_or_callback.message.edit_reply_markup(keyboard)
        await message_or_callback.answer()

@shop_router.callback_query(F.data.startswith("delete_account"))
async def deleting_account(callback_query : CallbackQuery):
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="Отменить", callback_data="deleting:cancel"),
                InlineKeyboardButton(text="Подтвердить", callback_data="deleting:accept"))
    keyboard = builder.as_markup()
    await callback_query.answer(f"Вы уверены? \n\n"
                                f"Удаление приведет к потере прогресса, заказов и корзин (деньги вернутся в ближайшее время). Чат будет очищен, перезапуск создаст новый аккаунт",
                                show_alert=True)
    await callback_query.message.edit_caption(caption="Подтвердите удаление")
    await callback_query.message.edit_reply_markup(reply_markup=keyboard)
    await callback_query.answer()

@shop_router.callback_query(F.data.startswith("deleting"))
async def deleting(callback_query : CallbackQuery):
    _, choice = callback_query.data.split(":")
    tg_id = callback_query.from_user.id
    if choice == "cancel":
        await show_profile(callback_query)
    else:
        async with async_session() as session:
            result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
            result = result.scalar()
            await session.execute(delete(Cart).where(Cart.user_id == result))
            await session.execute(delete(Users).where(Users.tg_id == tg_id))
            # await session.execute(delete(Orders).where(Orders.user_id == result))
            await session.commit()
    await callback_query.message.delete()
    await callback_query.message.answer("Аккаунт был успешно удален", reply_markup=get_restart_keyboard())
    await callback_query.answer()

# @shop_router.callback_query(F.data.startswith("delete_account"))
# async def show_choice_message(callback_query : CallbackQuery):
#     await callback_query.message.edit_caption(caption="Вы уверены?")
#     await callback_query.message.edit_reply_markup(reply_markup=get_deleting_keyboard())
#     await callback_query.answer()
#
# @shop_router.callback_query(F.data.startswith("deleting"))
# async def delete_account(callback_query: CallbackQuery):
#     builder = InlineKeyboardBuilder()
#     _, choice = callback_query.data.split(":")
#     if choice == "accept":
#         tg_id = callback_query.from_user.id
#         async with async_session() as session:
#             user_result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
#             user_id = user_result.scalar()
#             if user_id:
#                 await session.execute(
#                     delete(Cart).where(Cart.user_id == user_id)
#                 )
#                 await session.execute(
#                     delete(Users).where(Users.tg_id == tg_id)
#                 )
#                 await session.commit()
#         builder.row(InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu"))
#         keyboard = builder.as_markup()
#
#         await callback_query.message.edit_caption("Ваш аккаунт был успешно удален!")
#         await callback_query.message.edit_reply_markup(reply_markup=keyboard)
#     else:
#         await show_user_profile(callback_query)
#
#     await callback_query.answer()
#
# @shop_router.callback_query(F.data.startswith("cart"))
# async def show_shopping_cart(callback_query = CallbackQuery):
#     async with async_session() as session:
#         tg_id = callback_query.from_user.id
#         users_list = []
#         result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
#         users = result.scalar()
#         result = await session.execute(select(Cart.id).where(Cart.user_id == users))
#         cart_id = result.scalars().all()
#         if cart_id:
#             await callback_query.message.edit_text("У вас уже есть корзина. Вы можете использовать команду /profile, чтобы посмотреть свой профиль.")
#             keyboard = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Открыть корзину", callback_data="open_cart")]])
#         else:
#             await callback_query.message.edit_text("У вас еще нет корзины, хотите ее завести?")
#             keyboard =get_shopping_choice_keyboard()
#         await callback_query.message.edit_reply_markup(reply_markup=keyboard)
#         await callback_query.answer()
#
#
# @shop_router.callback_query(F.data.startswith("create_cart"))
# async def create_cart(callback_query : CallbackQuery):
#     builder = InlineKeyboardBuilder()
#     username = callback_query.from_user.username
#     fullname = f"{callback_query.from_user.first_name} {callback_query.from_user.last_name}"
#     tg_id = callback_query.from_user.id
#     async with async_session() as session:
#         result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
#         user_id = result.scalar()
#         query = insert(Cart).values(user_id = user_id)
#         result = await session.execute(query)
#         await session.commit()
#     builder.row(InlineKeyboardButton(text="Открыть корзину", callback_data="open_cart"),
#                 InlineKeyboardButton(text="Назад в главное меню", callback_data="back_to_main_menu"))
#     keyboard = builder.as_markup()
#     await callback_query.message.edit_text("Kорзина успешна созданa! Вы можете использовать команду /profile, чтобы посмотреть свой профиль.")
#     await callback_query.message.edit_reply_markup(reply_markup=keyboard)
#     await callback_query.answer()
#
# @shop_router.callback_query(F.data.startswith("open_cart"))
# async def show_cart(callback_query : CallbackQuery):
#     builder = InlineKeyboardBuilder()
#     tg_id = callback_query.message.from_user.id
#     async with async_session() as session:
#         result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
#         user_id = result.scalar()
#         result = await session.execute(select(Cart).where(Cart.user_id == user_id))
#         cart = result.scalars().all()
#         if cart == [] or cart == [None]:
#             cart_media = InputMediaPhoto(
#                 media = FSInputFile("img/logo.png"),
#                 caption = "Ваша корзина пока что пуста. Перейдите в каталог и найдите что-нибудь по душе!"
#             )
#             builder.row(InlineKeyboardButton(text="Перейти в каталог", callback_data="catalog:0"))
#             keyboard = builder.as_markup()
#         else:
#             query = select(Cart.product_id, Cart.amount, Cart.total_price).where(Cart.user_id == user_id)
#             async with async_session() as session:
#                 result = await session.execute(query)
#                 result = result.scalars().all()
#             print(result)
#             cart_media = InputMediaPhoto(
#                 media=FSInputFile("img/logo.png"),
#                 caption="Ваша корзина пока что пуста! Перейдите в каталог и найдите что-нибудь по душе!"
#             )
#             builder.row(InlineKeyboardButton(text="Следующая страница", callback_data="cart:{page_num + 1}"))
#             keyboard = builder.as_markup()
#         await callback_query.message.edit_media(cart_media)
#         await callback_query.message.edit_reply_markup(reply_markup=keyboard)
#         await callback_query.answer()
#
#
# @shop_router.callback_query(F.data.startswith("add_to_cart"))
# async def adding_to_cart(callback_query : CallbackQuery):
#     _, product_id, price, product_size = callback_query.data.split(":")
#     product_id = int(product_id)
#     price = int(price)
#     tg_id = callback_query.from_user.id
#     query = select(Users.id).where(Users.tg_id == tg_id)
#     async with async_session() as session:
#         result = await session.execute(query)
#         user_id = result.scalar()
#         query = select(Cart.id).where(Cart.user_id == user_id, Cart.product_id == None)
#         result = await session.execute(query)
#         cart = result.scalars().all()
#         cart = cart[0]
#         if cart:
#             query = update(Cart).where(Cart.user_id == user_id, Cart.product_id == None).values(Cart.user_id == user_id, )
#
#     await callback_query.answer()

