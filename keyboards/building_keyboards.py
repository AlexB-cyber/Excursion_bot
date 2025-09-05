from aiogram import Bot, Dispatcher

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy import select, func


from databases.database3 import (async_session, Buildings, Images, Questions)

token = "7935129176:AAFFsC7tRtBry40kOr9LZjuE-oYqrT3HS20"

bot = Bot(token=token)
dp = Dispatcher()

def get_building_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Кузня", callback_data=f"building:forge"),
                InlineKeyboardButton(text="Бутылка", callback_data=f"building:bottle")
            ],
            [
                InlineKeyboardButton(text="Дом коменданта", callback_data=f"building:commandants_house"),
                InlineKeyboardButton(text="Дом 12", callback_data=f"building:twelve_house")
            ]
        ],
    )

async def get_building_info(building_name):
    async with async_session() as session:
        photo_id_query = select(Buildings.photo_id).where(Buildings.name == building_name)
        result = await session.execute(photo_id_query)
        photo_id = result.scalar()
        description_query = select(Buildings.description).where(Buildings.name == building_name)
        result = await session.execute(description_query)
        description = result.scalar()
        query = select(Images.name).where(Images.id == photo_id)
        result = await session.execute(query)
        photo_name = f"img/{result.scalar()}"
        return photo_name, description

async def get_stage_keyboard(building_name):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Назад", callback_data="back"),
            InlineKeyboardButton(text="Викторина", callback_data=f"quiz:{building_name}:0")]
        ])

async def get_answer_keyboard(question_number, question_id, building_name):
    async with async_session() as session:
        building_stmt = select(Buildings.id).where(Buildings.name == building_name)
        building_id = (await session.execute(building_stmt)).scalar()

        result = select(func.count(Questions.id)).where(Questions.building_id == building_id)
        count = (await session.execute(result)).scalar()

    builder = InlineKeyboardBuilder()
    builder.row(
            InlineKeyboardButton(text="1", callback_data=f"answer:{question_number}:{question_id}:1"),
            InlineKeyboardButton(text="2", callback_data=f"answer:{question_number}:{question_id}:2"),
            InlineKeyboardButton(text="3", callback_data=f"answer:{question_number}:{question_id}:3"),
            InlineKeyboardButton(text="4", callback_data=f"answer:{question_number}:{question_id}:4")
        )
    if question_number == 0:
        builder.row(InlineKeyboardButton(text="Следующий вопрос", callback_data=f"quiz:{building_name}:{int(question_number)+1}"))
    elif int(question_number) == count -1:
        builder.row(InlineKeyboardButton(text="Предыдущий вопрос", callback_data=f"quiz:{building_name}:{int(question_number)-1}"))
        builder.row(InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_menu"))
    else:
        builder.row(InlineKeyboardButton(text="Следующий вопрос", callback_data=f"quiz:{building_name}:{int(question_number)+1}"),
                    InlineKeyboardButton(text="Предыдущий вопрос", callback_data=f"quiz:{building_name}:{int(question_number)-1}"))
    return builder.as_markup()


async def get_move_keyboard(question_number, building_name):
    async with async_session() as session:
        building_stmt = select(Buildings.id).where(Buildings.name == building_name)
        building_id = (await session.execute(building_stmt)).scalar()

        result = select(func.count(Questions.id)).where(Questions.building_id == building_id)
        count = (await session.execute(result)).scalar()

        builder = InlineKeyboardBuilder()
        print(question_number)
        if int(question_number) == 0:
            builder.row(InlineKeyboardButton(
                text="Следующий вопрос",
                callback_data=f"quiz:{building_name}:{int(question_number) + 1}"
            ))
        elif int(question_number) == count - 1:
            builder.row(InlineKeyboardButton(text="Предыдущий вопрос", callback_data=f"quiz:{building_name}:{int(question_number) - 1}"))
            builder.row(InlineKeyboardButton(text="Выйти в главное меню", callback_data="back_to_menu"))
        else:
            builder.row(
                InlineKeyboardButton(text="Предыдущий вопрос", callback_data=f"quiz:{building_name}:{int(question_number) - 1}"),
                InlineKeyboardButton(text="Следующий вопрос", callback_data=f"quiz:{building_name}:{int(question_number) + 1}")
            )

        return builder.as_markup()