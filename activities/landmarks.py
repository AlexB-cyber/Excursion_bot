from pydoc import describe

from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command
from aiogram.types import (Message, InlineKeyboardMarkup,
                           InlineKeyboardButton, CallbackQuery, FSInputFile, InputMediaPhoto)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy import update, insert, select, func
from sqlalchemy.sql.functions import array_agg

from databases.database3 import async_session, Users, Landmarks, Images, Audio, Cart, landmarks_list

token = "7935129176:AAFFsC7tRtBry40kOr9LZjuE-oYqrT3HS20"

bot = Bot(token=token)
dp = Dispatcher()

# landmarks_list = []
# AUDIO = False

async def get_language(message_or_callback):
    tg_id = message_or_callback.from_user.id
    async with async_session() as session:
        english = await session.execute(select(Users.english_tour).where(Users.tg_id == tg_id))
        english = english.scalar()
    if english:
        from keyboards import eng_shop_keyboards as keyboard
    else:
        from keyboards import shop_keyboards as keyboard
    return english, keyboard

landmarks_router = Router()

def get_start_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard = [
            [InlineKeyboardButton(text="Начать", callback_data="show_landmark:0:0")]
        ]
    )
async def get_next_landmark_keyboard(landmark_number, landmark_amount, tg_id, image_num, image_name, image_amount):
    builder = InlineKeyboardBuilder()
    if image_num == 0:
        builder.row(InlineKeyboardButton(text='→', callback_data=f"show_images:{int(image_num) + 1}:{image_name}:{landmark_number}:{landmark_amount}:{image_amount}"))
    elif image_num == image_amount - 1:
        builder.row(InlineKeyboardButton(text='←', callback_data=f"show_images:{int(image_num) - 1}:{image_name}:{landmark_number}:{landmark_amount}:{image_amount}"))
    else:
        builder.row(InlineKeyboardButton(text='←', callback_data=f"show_images:{int(image_num) - 1}:{image_name}:{landmark_number}:{landmark_amount}:{image_amount}"),
                    InlineKeyboardButton(text='→', callback_data=f"show_images:{int(image_num) + 1}:{image_name}:{landmark_number}:{landmark_amount}:{image_amount}"))
    if landmark_number == 0:
        builder.row(InlineKeyboardButton(text='Далее', callback_data=f"show_landmark:{landmark_number + 1}:0"))
    elif landmark_number == landmark_amount - 1:
        builder.row(InlineKeyboardButton(text='Назад', callback_data=f"show_landmark:{landmark_number - 1}:0"),
                    InlineKeyboardButton(text="К зданиям острова", callback_data=f"buildings:forge"),
                    InlineKeyboardButton(text="В магазин", callback_data=f"shop"))
        builder.adjust(1, 1, 2)
        if image_num == 0 or image_num == image_amount - 1:
            builder.adjust(1, 1, 2)
        else:
            builder.adjust(2, 1, 2)
        async with async_session() as session:
            await session.execute(update(Users).where(Users.tg_id == tg_id).values(landmarks_done = True))
            await session.commit()
    else:
        builder.row(
            InlineKeyboardButton(text='Назад', callback_data=f"show_landmark:{int(landmark_number) - 1}:0"),
            InlineKeyboardButton(text='Далее', callback_data=f"show_landmark:{int(landmark_number) + 1}:0"))

    return builder.as_markup()


@landmarks_router.message(F.text=="Прогулка по улице")
async def welcome_outside_message(message_or_callback):
    if isinstance(message_or_callback, Message):
        await message_or_callback.answer("Давайте исследуем главные места для отдыха и прогулок на острове: \n"
                             "Мы попадаем на остров со стороны ул. Труда и сразу погружаемся в историческое пространство Петербурга. \n"
                             "Наша экскурсия начинается здесь...", reply_markup=get_start_keyboard())
    else:
        caption = "Давайте исследуем главные места для отдыха и прогулок на острове: \n"
        "Мы попадаем на остров со стороны ул. Труда и сразу погружаемся в историческое пространство Петербурга. \n"
        "Наша экскурсия начинается здесь..."
        photo = FSInputFile("img/island_building_view.png")
        landmark_media = InputMediaPhoto(
            media=photo,
            caption=caption
        )
        await message_or_callback.message.edit_media(landmark_media, reply_markup=get_start_keyboard())
        await message_or_callback.answer()

@landmarks_router.callback_query(F.data.startswith("landmarks"))
async def show_landmarks(callback_query : CallbackQuery):
    await welcome_outside_message(callback_query)


@landmarks_router.callback_query(F.data.startswith("show_landmark"))
async def show_landmark(callback_query: CallbackQuery):
    global landmarks_list
    tg_id = callback_query.from_user.id
    _, landmark_number, image_num = callback_query.data.split(":")
    if not landmarks_list:
        async with async_session() as session:
            result = await session.execute(
                select(Landmarks.name, Landmarks.description, Landmarks.photo_id)
            )
            landmarks_list = result.all()

    landmark_info = landmarks_list[int(landmark_number)]
    landmark_amount = len(landmarks_list)
    name, description, photo_id = landmark_info

    async with async_session() as session:
        main_image_name = await session.scalar(
            select(Images.name).where(Images.id == photo_id)
        )
        photo_path = FSInputFile(f"img/{main_image_name}")

        base_name = main_image_name.replace(".png", "")
        image_count = await session.scalar(
            select(func.count(Images.id)).where(Images.name.ilike(f"{base_name}%"))
        )

    landmark_media = InputMediaPhoto(
        media=photo_path,
        caption=f"{name}\n\n{description}"
    )

    await callback_query.message.edit_media(landmark_media)
    await callback_query.message.edit_reply_markup(
        reply_markup=await get_next_landmark_keyboard(
            int(landmark_number),
            landmark_amount,
            tg_id,
            int(image_num),
            base_name,
            image_count
        )
    )
    await callback_query.answer()


@landmarks_router.callback_query(F.data.startswith("show_images"))
async def show_another_image(callback_query: CallbackQuery):
    tg_id = callback_query.from_user.id
    _, image_num, image_name, landmark_number, landmark_amount, counter = callback_query.data.split(":")
    async with async_session() as session:
        result = await session.execute(select(Images.name).where(Images.name.ilike(f"{image_name}%")))
        images = result.scalars().all()
    image_media = InputMediaPhoto(
        media=FSInputFile(f"img/{images[int(image_num)]}"),
        caption=callback_query.message.caption
    )
    await callback_query.message.edit_media(media=image_media)
    await callback_query.message.edit_reply_markup(
        reply_markup=await get_next_landmark_keyboard(
            int(landmark_number),
            int(landmark_amount),
            tg_id,
            int(image_num),
            image_name,
            int(counter)
        )
    )
    await callback_query.answer()


# @landmarks_router.callback_query(F.data.startswith("start"))
# async def show_audio_choice(callback_query: CallbackQuery):
#     caption="Перед тем, как мы начнем экскурсию, выберите, хотите ли вы аудио или текстовую экскурсию"
#     await callback_query.message.edit_text(caption)
#     await callback_query.message.edit_reply_markup(reply_markup=get_audio_keyboard())
#     await callback_query.answer()
#
# @landmarks_router.callback_query(F.data.startswith("audio"))
# async def select_audio(callback_query : CallbackQuery):
#     global AUDIO
#     _, choice = callback_query.data.split(":")
#     builder = InlineKeyboardBuilder()
#     if choice == "off":
#         caption = "Отлично! Нажмите, чтобы начать экскурсию"
#         builder.row(InlineKeyboardButton(text="Перейти к экскурсии", callback_data="show_landmark:1"))
#     else:
#         async with async_session() as session:
#             tg_id = callback_query.from_user.id
#             result = await session.execute(select(Users.tg_id))
#             users = result.scalars().all()
#             result = await session.execute(select(Users.audio_tour).where(Users.tg_id == tg_id))
#             audio_tour = result.scalar()
#             if tg_id in users:
#                 caption = "У вас уже есть профиль"
#                 builder.row(InlineKeyboardButton(text="Перейти к экскурсии", callback_data="show_landmark:1"))
#                 if audio_tour == True:
#                     caption += "\nАудио-экскурсия включена"
#                     AUDIO = True
#                     builder.row(InlineKeyboardButton(text = "Выключить аудио", callback_data="switch_audio:on"))
#                 else:
#                     caption += "\nАудио-экскурсия выключена"
#                     builder.row(InlineKeyboardButton(text="Включить аудио", callback_data="switch_audio:off"))
#             else:
#                 caption = "Чтобы включить аудио-режим необходимо создать профиль, хотите ли вы это сделать?"
#                 builder.row(InlineKeyboardButton(text="Да", callback_data="create_profile"),
#                                     InlineKeyboardButton(text="Нет", callback_data="start"))
#     await callback_query.message.edit_text(caption)
#     await callback_query.message.edit_reply_markup(reply_markup=builder.as_markup())
#     await callback_query.answer()
#
# @landmarks_router.callback_query(F.data.startswith("create_profile"))
# async def create_profile(callback_query : CallbackQuery):
#     builder = InlineKeyboardBuilder()
#     builder.row(InlineKeyboardButton(text="Перейти к экскурсии", callback_data="show_landmark:1"))
#     username = callback_query.from_user.username
#     fullname = f"{callback_query.from_user.first_name} {callback_query.from_user.last_name}"
#     tg_id = callback_query.from_user.id
#     async with async_session() as session:
#         result = await session.execute(select())
#         query = insert(Users).values(username = username, fullname = fullname, tg_id = tg_id, audio_tour = True)
#         await session.execute(query)
#         await session.commit()
#     await callback_query.message.edit_text("Аккаунт успешна создан! Вы можете использовать команду /profile, чтобы посмотреть свой профиль. \n Теперь мы можем перейти к экскурсии!")
#     await callback_query.message.edit_reply_markup(reply_markup=builder.as_markup())
#     await callback_query.answer()
#
# @landmarks_router.callback_query(F.data.startswith("switch"))
# async def switch_audio_choice(callback_query : CallbackQuery):
#     _, current_choice = callback_query.data.split(":")
#     tg_id = callback_query.from_user.id
#     async with async_session() as session:
#         if current_choice == "on":
#             query = update(Users).where(Users.tg_id == tg_id).values(audio_tour = False)
#         else:
#             query = update(Users).where(Users.tg_id == tg_id).values(audio_tour = True)
#         await session.execute(query)
#         await session.commit()
#     await select_audio(callback_query)




# @landmarks_router.callback_query(F.data.startswith("show_landmark"))
# async def show_landmark(callback_query : CallbackQuery):
#     username = callback_query.from_user.username
#     fullname = f"{callback_query.from_user.first_name} {callback_query.from_user.last_name}"
#     tg_id = callback_query.from_user.id
#     _, landmark_number, image_number = callback_query.data.split(":")
#     async with async_session() as session:
#         result = await session.execute(select(Landmarks.name).where(Landmarks.id == int(landmark_number)))
#         name = result.scalar()
#         result = await session.execute(select(Landmarks.description).where(Landmarks.id == int(landmark_number)))
#         description = result.scalar()
#         result = await session.execute(select(Landmarks.photo_id).where(Landmarks.id == int(landmark_number)))
#         photo_id = result.scalar()
#         result = await session.execute(select(func.count(Landmarks.id)))
#         landmark_amount = result.scalar()
#         result = await session.execute(select(Images.name).where(Images.id == photo_id))
#         photo_name = result.scalar().replace(".png", "")
#         print(photo_name)
#         result = await session.execute(select(func.array_agg(Images.name)).where(Images.name.ilike(f"{photo_name}%")))
#         photo_list = result.scalars().all()
#         photo_list = photo_list[0]
#         print(photo_list)
#
#         photo_path = f"img/{photo_list[int(image_number)]}"
#         caption = callback_query.message.caption
#
#         landmark_media = InputMediaPhoto(
#             media = FSInputFile(photo_path),
#             caption = caption
#         )
#         await callback_query.message.edit_media(
#             landmark_media
#         )
#         await callback_query.message.edit_reply_markup(reply_markup=await get_next_landmark_keyboard(landmark_number, landmark_amount, photo_id))
#         await callback_query.message.answer()
        # result = await session.execute(select(Images.name).group_by(Images.name))
        # photo_name = result.scalar()
        # result = await session.execute(select(Images.name).filter(Images.name.like(f'{photo_name}%')))
        # image_list = result.scalars().all()
        # print(photo_name )
    #     result = await session.execute(select(Audio.name).where(Audio.id == audio_id))
    #     audio_path = f"audio/{result.scalar()}"
    #     result = await session.execute(select(func.count(Landmarks.id)))
    #     landmark_amount = result.scalar()
    #
    #     result = await session.execute(select(Users.tg_id))
    #     users = result.scalars().all()
    #     if tg_id not in users:
    #         query = insert(Users).values(username=username, fullname=fullname, tg_id=tg_id)
    #         result = await session.execute(query)
    #         result = await session.execute(select(Users.id).where(Users.tg_id == tg_id))
    #         user_id = result.scalar()
    #         query = insert(Cart).values(user_id=user_id)
    #         result = await session.execute(query)
    #         await session.commit()
    #     else:
    #         pass
    #
    #     print(photo_id)
    #
    #     landmark_media = InputMediaPhoto(
    #         media = FSInputFile(photo_path),
    #         caption = f"{name} \n \n{description}"
    #     )
    #
    #     if int(landmark_number) == landmark_amount:
    #         query = update(Users).where(Users.tg_id == tg_id).values(landmarks_done=True)
    #         result = await session.execute(query)
    #         await session.commit()
    #
    # await callback_query.message.edit_media(landmark_media)
    # await callback_query.message.edit_reply_markup(reply_markup=await get_next_landmark_keyboard(int(landmark_number), landmark_amount, photo_id))
    # await callback_query.answer()

# @landmarks_router.callback_query(F.data.startswith("another_image"))
# async def show_image(callback_query : CallbackQuery):
#     _, photo_id = callback_query.data.split(":")
#     photo_id = int(photo_id)
#     async with async_session() as session:
#         result = await session.execute(select(Images.name).where(Images.id == photo_id))
#         photo_path = f"img/{result.scalar()}"
#     landmark_media = InputMediaPhoto(
#         caption=callback_query.message.caption,
#         media=FSInputFile(photo_path)
#     )
#     await callback_query.message.edit_media(landmark_media)
#     await callback_query.message.edit_reply_markup(reply_markup=callback_query.message.reply_markup)
#     await callback_query.answer()