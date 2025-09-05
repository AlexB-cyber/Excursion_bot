import asyncio
import segno
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (Message, KeyboardButton, ReplyKeyboardMarkup, FSInputFile,
                           CallbackQuery, LabeledPrice, PreCheckoutQuery, InlineKeyboardButton)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy import select, insert, func, update
from datetime import datetime

from activities.shop import shop_router
from activities.buildings import buildings_router
from activities.landmarks import landmarks_router
from databases.database3 import async_session, Users, Cart, Orders

token = "7935129176:AAFFsC7tRtBry40kOr9LZjuE-oYqrT3HS20"
payment_token = "1744374395:TEST:09190757c3f690992ac7"

bot = Bot(token=token)
dp = Dispatcher()

#TODO: разнести обработчики, переписать логику локализацию, вынести выбор языка в отдельную команду

# PRODUCTS_INFO = None

dp.include_router(shop_router)
dp.include_router(buildings_router)
dp.include_router(landmarks_router)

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
            [KeyboardButton(text="Souvenirs` shop")]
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


@dp.message(Command("start"))
async def start_command(message_or_callback):
    if isinstance(message_or_callback, Message):
        await message_or_callback.answer(text="Выберите язык / Choose language:", reply_markup=get_language_keyboard())
    else:
        await message_or_callback.message.delete()
        await message_or_callback.message.answer(text="Выберите язык / Choose language:", reply_markup=get_language_keyboard())

@dp.callback_query(F.data.startswith("language"))
async def show_start_message(callback_query : CallbackQuery):
    _, choice = callback_query.data.split(":")
    tg_id = callback_query.from_user.id
    await db_checking(tg_id, callback_query)
    await callback_query.message.delete()
    if choice == "eng":
        async with async_session() as session:
            await session.execute(update(Users).where(Users.tg_id == tg_id).values(english_tour = True))
            await session.commit()
        caption = ("Welcome to the New Holland Island tour! "
                       "The island historically was a shipyard, but nowadays it is the culture centre where you can feel the spirit of an art. "
                       "Choose what you want to start with...")
        reply_markup = get_eng_welcome_keyboard()
        await callback_query.answer(text="You can always change language in /profile -> Settings", show_alert=False)
    else:
        async with async_session() as session:
            await session.execute(update(Users).where(Users.tg_id == tg_id).values(english_tour = False))
            await session.commit()
        caption = ("Добро пожаловать на экскурсию по острову Новая Голландия! "
                   "Этот искусственный остров раньше служил верфям, а сегодня стал культурным центром с атмосферой творчества."
                   " Выберите с чего хотите начать...")
        reply_markup = get_welcome_keyboard()
        await callback_query.answer(text="Вы всегда можете изменить язык в /profile -> Настройки", show_alert=False)

    island_view_img = FSInputFile("img/island_view.png")
    await callback_query.message.answer_photo(island_view_img, caption=caption, reply_markup=reply_markup)

    await callback_query.answer()

@dp.callback_query(F.data.startswith("back_to_main_menu"))
async def show_menu(message_or_callback):
    await start_command(message_or_callback)

@buildings_router.message(F.text=="Перезапустить")
async def restart(message: Message):
    await start_command(message_or_callback=message)

#PAYMENTS SISTEM

@dp.callback_query(F.data.startswith("create_order"))
async def pay_for_cart(callback_query : CallbackQuery):
    _, total_price = callback_query.data.split(":")
    prices = [LabeledPrice(label="RUB", amount=int(total_price) * 100)]
    await callback_query.message.answer_invoice(
        title="Оплата корзины",
        description="Приобретите товары",
        payload="order_payload",
        provider_token=payment_token,
        currency="RUB",
        prices=prices,
        photo_url="https://avatars.mds.yandex.net/i?id=f796bc0ccba46304ff31e24a28cadeabcf7492a1-8185177-images-thumbs&n=13",
        start_parameter="pay_order"
    )
    await callback_query.message.delete()

@dp.pre_checkout_query()
async def process_pre_checkout_query(pre_checkout_query : PreCheckoutQuery, bot : Bot):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def successful_payment(message : Message):
    tg_id = message.from_user.id
    code = ""
    cart = ""
    builder = InlineKeyboardBuilder()
    async with async_session() as session:
        result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
        user_id = result.scalar()
        result = await session.execute(select(Cart.id).where(Cart.user_id == user_id, Cart.ordered == False))
        result = result.scalars().all()
        date_time = datetime.now()
        for elements in result:
            cart += f"{str(elements)}!"
            await session.execute(update(Cart).where(Cart.id == elements).values(ordered = True))
        cart = list(cart)
        cart.pop(-1)
        cart = ''.join(cart)
        await session.execute(insert(Orders).values(user_id = user_id, carts = cart, date = date_time))
        await session.commit()
        result = await session.execute(select(func.max(Orders.id)).where(Orders.user_id == user_id, Orders.finished == False))
        order_id = result.scalar()

    code += f"{order_id}_{cart}"

    qrcode = segno.make_qr(f"order:{code}")
    qrcode.save(f"order_{code}.png", scale=30)

    photo = FSInputFile(f"order_{code}.png")

    builder.row(InlineKeyboardButton(text="Посмотреть содержимое заказа", callback_data=f"show_order:{order_id}"),
                InlineKeyboardButton(text="Мои заказы", callback_data="view_orders"))
    keyboard = builder.as_markup()

    await message.answer_photo(photo, text=f"Оплата успешно проведена! \nНомер вашего заказа: {order_id}\nСкажите номер или покажите этот QR-код на острове, чтобы получить свой заказ!", reply_markup=keyboard)

async def main():
    print("ready...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())