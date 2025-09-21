import asyncio
import segno
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (Message, KeyboardButton, ReplyKeyboardMarkup, FSInputFile,
                           CallbackQuery, LabeledPrice, PreCheckoutQuery, InlineKeyboardButton)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy import select, insert, func, update
from datetime import datetime

from activities.payment_system import payment_router
from activities.shop import shop_router, clear_cart
from activities.buildings import buildings_router
from activities.landmarks import landmarks_router
from databases.database3 import async_session, Users, Cart, Orders

from dotenv import load_dotenv, dotenv_values
import os

load_dotenv()

token = os.getenv('token')

bot = Bot(token=token)
dp = Dispatcher()

#TODO: разнести обработчики, переписать логику локализацию, вынести выбор языка в отдельную команду ✅
##TODO (updated): либо снова переписать логику локализации, либо создать функцию перевода товаров в корзине
###TODO (updated): переделать подгрузку товаров из корзины (вернуть загрузку через limit и offset кол-во товаров автоматически подгружать в начале работы бота)
####TODO: переписать обработчики в сторонних файлах (handler, в handler'e импортируем функции)
#####TODO: файл database_info.py -> json-file
######TODO: создать таблицу-текстовку
#######TODO: заполнить handler'ы

#ALEMBIC

dp.include_router(shop_router)
dp.include_router(buildings_router)
dp.include_router(landmarks_router)
dp.include_router(payment_router)

def get_language_keyboard():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="Русский", callback_data=f"language:rus"),
                InlineKeyboardButton(text="English", callback_data=f"language:eng"))
    return builder.as_markup()

def get_welcome_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Прогулка по улице")],
            [KeyboardButton(text="Экскурсия по зданиям острова")],
            [KeyboardButton(text="Магазин сувениров")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

def get_eng_welcome_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Outside walk")],
            [KeyboardButton(text="Island's building tour")],
            [KeyboardButton(text="Souvenirs' shop")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

async def db_checking(tg_id, message_or_callback):
    async with async_session() as session:
        result = await session.execute(select(Users.tg_id))
        user_list = result.scalars().all()
        if tg_id in user_list:
            pass
        else:
            fullname = message_or_callback.from_user.first_name + " " + message_or_callback.from_user.last_name
            username = message_or_callback.from_user.username
            query = insert(Users).values(tg_id = tg_id, fullname=fullname, username=username)
            await session.execute(query)
            await session.commit()

async def get_language(message_or_callback):
    tg_id = message_or_callback.from_user.id
    async with async_session() as session:
        result = await session.execute(select(Users.language).where(Users.tg_id == tg_id))
        language = result.scalar()
    return language

async def start_command(message):
    tg_id = message.from_user.id
    await db_checking(tg_id, message)
    language = await get_language(message)
    if language == "eng":
        caption = "Welcome to the New Holland Island tour! The island historically was a shipyard, but nowadays it is the culture centre where you can feel the spirit of an art. Choose what you want to start with..."
        keyboard = get_eng_welcome_keyboard()
    else:
        caption = "Добро пожаловать на экскурсию по острову Новая Голландия! Этот искусственный остров раньше служил верфям, а сегодня стал культурным центром с атмосферой творчества. Выберите с чего хотите начать..."
        keyboard = get_welcome_keyboard()
    island_view_img = FSInputFile("img/island_view.png")
    await message.answer_photo(island_view_img, caption=caption, reply_markup=keyboard)

@dp.message(Command("change_language"))
async def show_start_message(message : Message):
    await message.answer(text="Выберите язык / Choose language:", reply_markup=get_language_keyboard())

@dp.callback_query(F.data.startswith("back_to_main_menu"))
async def show_menu(message_or_callback):
    await start_command(message_or_callback)

@buildings_router.message(F.text=="Перезапустить")
async def restart(message: Message):
    await start_command(message_or_callback=message)

@dp.callback_query(F.data.startswith("language"))
async def change_language(callback_query : CallbackQuery):
    tg_id = callback_query.from_user.id
    _, choice = callback_query.data.split(":")
    async with async_session() as session:
        await session.execute(update(Users).where(Users.tg_id == tg_id).values(language = choice))
        await session.commit()
    if choice == "eng":
        await callback_query.answer("Language was successfully changed. You can always change it back in profile")
        await callback_query.answer("Unfortunately now switching the language clears cart. It'll fixed soon")
    elif choice == "rus":
        await callback_query.answer("Язык успешно изменен. Вы всегда можете сменить его в профиле!")
        await callback_query.answer("К сожалению, на данный момент смена языка приводит к очищению корзину. Это будет вскоре исправлено")
    await callback_query.answer()
    # await clear_cart(callback_query)
    await start_command(callback_query)

async def main():
    print("ready...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())