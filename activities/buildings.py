from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command
from aiogram.types import (Message, InlineKeyboardMarkup,
                           InlineKeyboardButton, CallbackQuery, FSInputFile, InputMediaPhoto)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy import select, delete, func, distinct, update
from sqlalchemy.dialects.mysql import insert

import keyboards.eng_building_keyboard
from databases.database3 import async_session, Images, Cart, Users
from keyboards.building_keyboards import get_building_keyboard
from keyboards.shop_keyboards import get_shopping_keyboard

token = "7935129176:AAFFsC7tRtBry40kOr9LZjuE-oYqrT3HS20"

bot = Bot(token=token)
dp = Dispatcher()

buildings_router = Router()

async def get_language(message_or_callback):
    tg_id = message_or_callback.from_user.id
    async with async_session() as session:
        english = await session.execute(select(Users.english_tour).where(Users.tg_id == tg_id))
        english = english.scalar()
    if english:
        from keyboards import eng_building_keyboard as keyboard
        from databases.database3 import Buildings_eng as Buildings, Questions_eng as Questions, Answers_eng as Answers
    else:
        from keyboards import building_keyboards as keyboard
        from databases.database3 import Buildings as Buildings, Questions as Questions, Answers as Answers

    return english, keyboard, Buildings, Questions, Answers

@buildings_router.message(F.text=="Экскурсия по зданиям острова")
async def welcome_building_message(message: Message):
    tg_id = message.from_user.id
    await message.answer("Давайте я кратко познакомлю вас с главными зданиями острова:",
                             reply_markup=get_building_keyboard())
    async with async_session() as session:
        await session.execute(update(Users).where(Users.tg_id == tg_id).values(buildings_done = 0))
        await session.commit()

@buildings_router.message(F.text == "Island's building tour")
async def welcome_building_eng_message(message : Message):
    tg_id = message.from_user.id
    await message.answer("Let me rapidly introduce you main Island's buildings: ",
                         reply_markup=keyboards.eng_building_keyboard.get_building_keyboard())
    async with async_session() as session:
        await session.execute(update(Users).where(Users.tg_id == tg_id).values(buildings_done=0))
        await session.commit()

@buildings_router.callback_query(F.data.startswith("shop"))
async def show_shop(callback_query : CallbackQuery):
    english, keyboard, Buildings, Questions, Answers = await get_language(callback_query)
    if english:
        await callback_query.message.edit_caption(
            caption="Welcome to the souvenir shop!",
            reply_markup=get_shopping_keyboard()
        )
    else:
        from keyboards.eng_shop_keyboards import get_shopping_keyboard as reply
        await callback_query.message.edit_caption(
            caption="Добро пожаловать в магазин тематических сувениров!",
            reply_markup=reply()
        )
    
@buildings_router.callback_query(F.data.startswith("building"))
async def show_building_info(callback_query : CallbackQuery):
    tg_id = callback_query.from_user.id
    _, building_name = callback_query.data.split(":")
    english, keyboard, Buildings, Questions, Answers = await get_language(callback_query)
    async with async_session() as session:
        # await session.execute(update(Users).where(Users.tg_id == tg_id).values(buildings_done=0))
        # await session.commit()
        result = await session.execute(select(Buildings.photo_id).where(Buildings.name == building_name))
        photo_id = result.scalar()
        result = await session.execute(select(Buildings.description).where(Buildings.name == building_name))
        description = result.scalar()
        result = await session.execute(select(Images.name).where(Images.id == photo_id))
        photo_path = f"img/{result.scalar()}"

        building_media = InputMediaPhoto(
            media=FSInputFile(photo_path),
            caption=description
        )
        await callback_query.message.edit_media(building_media)
        await callback_query.message.edit_reply_markup(reply_markup = await keyboard.get_stage_keyboard(building_name))
        await callback_query.answer()

@buildings_router.callback_query(F.data.startswith("back_to_menu"))
async def show_building_menu(callback_query : CallbackQuery):
    english, keyboard, Buildings, Questions, Answers = await get_language(callback_query)
    if english:
        menu_media = InputMediaPhoto(
            media=FSInputFile("img/island_view_night.png"),
            caption="Welcome to the New Holland Island tour! "
                    "The island historically was a shipyard, but nowadays it is the culture centre where you can feel the spirit of an art. "
                    "Choose what you want to start with..."
        )
    else:
        menu_media = InputMediaPhoto(
            media = FSInputFile("img/island_view_night.png"),
            caption = "Добро пожаловать на экскурсию по острову Новая Голландия! "
                      "Этот искусственный остров раньше служил верфями, а сегодня стал культурным центром с атмосферой творчества. "
                      "Выберите с чего хотите начать..."
        )
    await callback_query.message.edit_media(menu_media)
    await callback_query.message.edit_reply_markup(reply_markup=keyboard.get_building_keyboard())
    await callback_query.answer()

@buildings_router.callback_query(F.data.startswith("quiz"))
async def show_building_quiz(callback_query : CallbackQuery):
    username = callback_query.from_user.username
    fullname = f"{callback_query.from_user.first_name} {callback_query.from_user.last_name}"
    tg_id = callback_query.from_user.id
    _, building_name, question_number = callback_query.data.split(":")
    question_number = int(question_number)
    english, keyboard, Buildings, Questions, Answers = await get_language(callback_query)
    async with async_session() as session:
        result = await session.execute(select(Users.tg_id))
        users = result.scalars().all()
        if tg_id not in users:
            query = insert(Users).values(username=username, fullname=fullname, tg_id=tg_id)
            result = await session.execute(query)
            result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
            user_id = result.scalar()
            query = insert(Cart).values(user_id=user_id)
            result = await session.execute(query)
            await session.commit()
        else:
            pass

        result = await session.execute(select(Buildings.id).where(Buildings.name == building_name))
        building_id = result.scalar()
        result = await session.execute(select(Questions.text).where(Questions.building_id == building_id))
        question_text = result.scalars().all()
        question_text = question_text[question_number]
        result = await session.execute(select(Questions.id).where(Questions.text == question_text))
        question_id = result.scalar()
        result = await session.execute(select(Questions.photo_id).where(Questions.id == question_id))
        photo_id = result.scalar()
        result = await session.execute(select(Images.name).where(Images.id == photo_id))
        photo_path = f"img/{result.scalar()}"
        result = await session.execute(select(Answers.text).where(Answers.question_id == question_id))
        answer_text = result.scalars().all()
        caption = f"{question_text} \n"
        for i in range(0, len(answer_text)):
            caption += f"{i + 1}. {answer_text[i]} \n"

        media = InputMediaPhoto(
            media = FSInputFile(photo_path),
            caption=caption
        )

        await callback_query.message.edit_media(media)
        await callback_query.message.edit_reply_markup(reply_markup=await keyboard.get_answer_keyboard(question_number, question_id, building_name))
        await callback_query.answer()

@buildings_router.callback_query(F.data.startswith("answer"))
async def answer_checking(callback_query : CallbackQuery):
    tg_id = callback_query.from_user.id
    _, question_number, question_id, user_answer = callback_query.data.split(":")
    caption = callback_query.message.caption
    english, keyboard, Buildings, Questions, Answers = await get_language(callback_query)
    async with async_session() as session:
        result = await session.execute(select(Questions.correct_answer, Questions.building_id).where(Questions.id == int(question_id)))
        result = result.all()
        question_info = result[0]
        (correct_answer, building_id) = question_info
        result = await session.execute(select(Buildings.name).where(Buildings.id == building_id))
        building_name = result.scalar()
        if correct_answer == int(user_answer):
            if english:
                caption = "Correctly!"
            else:
                caption = "Абсолютно верно!"
            keyboard = await keyboard.get_move_keyboard(int(question_number), building_name)
            await session.execute(update(Users).where(Users.tg_id == tg_id).values(buildings_done = Users.buildings_done + 1))
            await session.commit()
            result = await session.execute(select(Users.buildings_done).where(Users.tg_id == tg_id))
            counter = result.scalar()
            if counter == 8:
                caption += "\n\nВы прошли все викторины" if not english else "You've done all the questions"
                builder = InlineKeyboardBuilder()
                if not english:
                    builder.row(InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_main_menu"),
                                InlineKeyboardButton(text="В магазин", callback_data="shop"),
                                InlineKeyboardButton(text="К достопримечательностям", callback_data="landmarks"))
                else:
                    builder.row(InlineKeyboardButton(text="Back to main menu", callback_data="back_to_main_menu"),
                                InlineKeyboardButton(text="To the souvenir shop", callback_data="shop"),
                                InlineKeyboardButton(text="To the landmarks", callback_data="landmarks"))
                builder.adjust(1)
                keyboard = builder.as_markup()
        else:
            if "К сожалению, это неверно. Попробуйте еще раз: \n \n" in caption or "Unfortunately, it's incorrect. Try again: \n\n " in caption:
                caption = caption
            else:
                if english:
                    caption = "Unfortunately, it's incorrect. Try again: \n\n" + caption
                else:
                    caption = "К сожалению, это неверно. Попробуйте еще раз: \n \n" + caption
            keyboard = callback_query.message.reply_markup
        await callback_query.message.edit_caption(caption=caption)
        await callback_query.message.edit_reply_markup(reply_markup=keyboard)
        await callback_query.answer()

    # async with async_session() as session:
    #     result = await session.execute(select(Questions.correct_answer).where(Questions.id == int(question_id)))
    #     correct_answer = result.scalar()
    #     result = await session.execute(select(Questions.building_id).where(Questions.id == int(question_id)))
    #     building_id = result.scalar()
    #     result = await session.execute(select(Buildings.name).where(Buildings.id == building_id))
    #     building_name = result.scalar()
    #     if correct_answer == int(user_answer):
    #         caption = "Абсолютно верно!"
    #         keyboard = await get_move_keyboard(int(question_number), building_name)
    #         await session.execute(update(Users).where(Users.tg_id == tg_id).values(buildings_done = Users.buildings_done + 1))
    #         await session.commit()
    #         result = await session.execute(select(Users.buildings_done).where(Users.tg_id == tg_id))
    #         counter = result.scalar()
    #         if counter == 8:
    #             caption += "\n\nВы прошли все викторины"
    #             builder = InlineKeyboardBuilder()
    #             builder.row(InlineKeyboardButton(text="back", callback_data="back_to_main_menu"))
    #             keyboard = builder.as_markup()
    #     else:
    #         if "К сожалению, это неверно. Попробуйте еще раз: \n \n" in caption:
    #             caption = caption
    #         else:
    #             caption = "К сожалению, это неверно. Попробуйте еще раз: \n \n" + caption
    #         keyboard = callback_query.message.reply_markup
    #     await callback_query.message.edit_caption(caption=caption)
    #     await callback_query.message.edit_reply_markup(reply_markup=keyboard)
    #     await callback_query.answer()