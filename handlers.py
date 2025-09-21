import asyncio
import segno
from aiogram import Bot, Dispatcher, F, Router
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

