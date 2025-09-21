from datetime import datetime

import segno
from aiogram import Bot, Dispatcher, F, Router
from aiogram.types import CallbackQuery, LabeledPrice, PreCheckoutQuery, Message, FSInputFile, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy import select, update, insert, func

from databases.database3 import async_session, Users, Cart, Orders

from dotenv import load_dotenv
import os

load_dotenv()

token = os.getenv('token')
payment_token = os.getenv('payment_token')

bot = Bot(token=token)
dp = Dispatcher()

payment_router = Router()

async def get_language(message_or_callback):
    tg_id = message_or_callback.from_user.id
    async with async_session() as session:
        language = await session.execute(select(Users.language).where(Users.tg_id == tg_id))
        language = language.scalar()
    return language

async def pay_for_cart(callback_query : CallbackQuery):
    _, total_price = callback_query.data.split(":")
    language = await get_language(callback_query)
    prices = [LabeledPrice(label="RUB", amount=int(total_price) * 100)]
    if language == "eng":
        await callback_query.message.answer_invoice(
            title="Cart payment",
            description="Receive the products from your cart",
            payload="order_payload",
            provider_token=payment_token,
            currency="RUB",
            prices=prices,
            photo_url="https://avatars.mds.yandex.net/i?id=f796bc0ccba46304ff31e24a28cadeabcf7492a1-8185177-images-thumbs&n=13",
            start_parameter="pay_order"
        )
    else:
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

@payment_router.pre_checkout_query()
async def process_pre_checkout_query(pre_checkout_query : PreCheckoutQuery, bot : Bot):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@payment_router.message(F.successful_payment)
async def successful_payment(message : Message):
    language = await get_language(message)
    tg_id = message.from_user.id
    code = ""
    cart = ""
    await message.delete()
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
    if language == "eng":
        builder.row(InlineKeyboardButton(text="View order's filling", callback_data=f"show_order:{order_id}"),
                    InlineKeyboardButton(text="My orders", callback_data="view_orders"))
        keyboard = builder.as_markup()

        await message.answer_photo(photo, caption=f"Payment successfully happened! \nYour order´s id: {order_id}\nSay this id or show this QR-code on The Island to get all the products!", reply_markup=keyboard)
    else:
        builder.row(InlineKeyboardButton(text="Посмотреть содержимое заказа", callback_data=f"show_order:{order_id}"),
                    InlineKeyboardButton(text="Мои заказы", callback_data="view_orders"))
        keyboard = builder.as_markup()

        await message.answer_photo(photo, caption=f"Оплата успешно проведена! \nНомер вашего заказа: {order_id}\nСкажите этот номер или покажите QR-код на Острове, чтобы получить свои покупки!", reply_markup=keyboard)