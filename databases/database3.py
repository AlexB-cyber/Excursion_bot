from numbers import Real

from sqlalchemy.dialects.mysql import BIGINT
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, select, Float, DateTime, text
from sqlalchemy.orm import declarative_base
import asyncio
import psycopg2

from dotenv import load_dotenv, dotenv_values
import os
from databases.database_info import image_names, buildings_list, question_list, answer_list, landmarks_list, type_list, products_list

load_dotenv()

password = os.getenv('password')
DATABASE_URL = f"postgresql+asyncpg://postgres:{password}@localhost/database_bot_island"

async_engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    pool_size=10,
    max_overflow=20,
)

Base = declarative_base()

async_session = sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

class Images(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)
    building = relationship("Buildings", back_populates="photo", foreign_keys="Buildings.photo_id")
    landmark = relationship("Landmarks", back_populates="photo", foreign_keys="Landmarks.photo_id")
    product = relationship("Products", back_populates="photo", foreign_keys="Products.photo_id")

class Audio(Base):
    __tablename__ = "audio"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)
    landmark = relationship("Landmarks", back_populates="audio")

class Buildings(Base):
    __tablename__ = "buildings"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100))
    description = Column(String(300), unique=True)
    done = Column(Boolean, default=False)
    photo_id = Column(Integer, ForeignKey("images.id"))
    language = Column(String(10))
    photo = relationship("Images", back_populates="building", foreign_keys=[photo_id])
    question = relationship("Questions", back_populates="building")


class Questions(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    text = Column(String(100), unique=True)
    building_id = Column(Integer, ForeignKey("buildings.id"))
    photo_id = Column(Integer, ForeignKey("images.id"))
    correct_answer = Column(Integer)
    done = Column(Boolean, default=False)
    building = relationship("Buildings", back_populates="question")
    answer = relationship("Answers", back_populates="question")

class Answers(Base):
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    text = Column(String(100))
    language = Column(String(10))
    question_id = Column(Integer, ForeignKey("questions.id"))
    question = relationship("Questions", back_populates="answer")

class Landmarks(Base):
    __tablename__ = "landmarks"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100), unique=True)
    description = Column(String(1000))
    photo_id = Column(Integer, ForeignKey("images.id"))
    audio_id = Column(Integer, ForeignKey("audio.id"))
    photo = relationship("Images", back_populates="landmark")
    audio = relationship("Audio", back_populates="landmark")

class ProductTypes(Base):
    __tablename__ = "product_types"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(50), unique=True)
    product = relationship("Products", back_populates="product_type")
    # Убрано отношение к несуществующей таблице products_eng

class Products(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100))
    description = Column(String(400))
    price = Column(Integer)
    size = Column(String(100), nullable=True)
    type_id = Column(Integer, ForeignKey("product_types.id"))
    photo_id = Column(Integer, ForeignKey("images.id"))
    language = Column(String(10))
    product_type = relationship("ProductTypes", back_populates="product")
    photo = relationship("Images", back_populates="product")

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    username = Column(String(50))
    fullname = Column(String(100))
    tg_id = Column(BIGINT, unique=True)
    landmarks_done = Column(Boolean, default=False)
    buildings_done = Column(Integer, default = 0)
    # audio_tour = Column(Boolean, default=False)
    language = Column(String(10), default="rus")
    cart = relationship("Cart", back_populates="user")
    order = relationship("Orders", back_populates="user")


class Cart(Base):
    __tablename__ = "cart"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)
    amount = Column(Integer, nullable=True)
    total_price = Column(Integer, nullable=True)
    ordered = Column(Boolean, default=False)
    user = relationship("Users", back_populates="cart")
    # Убрана связь с Orders

class Orders(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    carts = Column(String)
    date = Column(DateTime)
    finished = Column(Boolean, default=False)
    user = relationship("Users", back_populates="order")
 # Исправлено на Questions_eng

# class Questions_eng(Base):
#     __tablename__ = "questions_eng"
#
#     id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
#     text = Column(String(200), unique=True)
#     building_id = Column(Integer, ForeignKey("buildings_eng.id"))  # Важно: ForeignKey к buildings_eng.id
#     photo_id = Column(Integer, ForeignKey("images.id"))
#     correct_answer = Column(Integer)
#     done = Column(Boolean, default=False)
#     building = relationship("Buildings_eng", back_populates="question")  # Обратное отношение
#     answer = relationship("Answers_eng", back_populates="question")

# class Answers_eng(Base):
#     __tablename__ = "answers_eng"
#
#     id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
#     text = Column(String(100))
#     question_id = Column(Integer, ForeignKey("questions_eng.id"))  # Важно: ForeignKey к questions_eng.id
#     question = relationship("Questions_eng", back_populates="answer")

# class Landmarks_eng(Base):
#     __tablename__ = "landmarks_eng"
#
#     id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
#     name = Column(String(100), unique=True)
#     description = Column(String(1000))
#     photo_id = Column(Integer, ForeignKey("images.id"))
#     audio_id = Column(Integer, ForeignKey("audio.id"))
#     photo = relationship("Images", back_populates="landmark")
#     audio = relationship("Audio", back_populates="landmark")
#
async def init_db():
    async with async_engine.begin() as conn:
        # Удаляем таблицы с CASCADE
        await conn.execute(text("DROP TABLE IF EXISTS answers_eng CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS questions_eng CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS buildings_eng CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS answers CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS questions CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS cart CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS orders CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS products CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS landmarks CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS buildings CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS users CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS product_types CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS images CASCADE"))
        await conn.execute(text("DROP TABLE IF EXISTS audio CASCADE"))

        # Создаем все таблицы заново
        await conn.run_sync(Base.metadata.create_all)

async def insert_images():
    async with async_session() as session:
        for image_name in image_names:
            session.add(Images(name=image_name))
        await session.commit()

async def insert_buildings():
    async with async_session() as session:
        for els in buildings_list:
            name = els[0]
            description = els[1]
            language = els[2]
            image_name = f"{name}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            session.add(Buildings(
                name=name,
                description = description,
                done=False,
                photo_id=photo_id,
                language=language
            ))
        await session.commit()

async def insert_questions():
    async with async_session() as session:
        for els in question_list:
            text = els[0]
            correct_answer = els[1]
            image_name = f"{els[3]}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            building_name = els[2]
            query = select(Buildings.id).where(Buildings.name == building_name)
            result = await session.execute(query)
            building_id = result.scalar()
            session.add(Questions(
                text = text,
                building_id = building_id,
                photo_id=photo_id,
                correct_answer=correct_answer
            ))
        await session.commit()


async def insert_answers():
    async with async_session() as session:
        for els in answer_list:
            answer_text = els[0]
            question_text = els[1]
            language = els[2]
            query = select(Questions.id).where(Questions.text == question_text)
            result = await session.execute(query)
            question_id = result.scalar()

            if question_id:
                session.add(Answers(
                    text=answer_text,
                    question_id=question_id,
                    language = language
                ))
        await session.commit()

async def insert_landmarks():
    async with async_session() as session:
        for els in landmarks_list:
            name = els[0]
            description = els[1]
            image_name = f"{els[2]}.png"

            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()

            session.add(Landmarks(
                name=name,
                description=description,
                photo_id=photo_id
            ))
        await session.commit()

async def insert_types():
    async with async_session() as session:
        for els in type_list:
            session.add(ProductTypes(
                name = els
            ))
        await session.commit()

async def insert_products():
    async with async_session() as session:
        for els in products_list:
            name = els[0]
            description = els[1]
            price = els[2]
            size = els[3]
            language = els[6]
            image_name = f"{els[5]}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            type_name = els[4]
            query = select(ProductTypes.id).where(ProductTypes.name == type_name)
            result = await session.execute(query)
            type_id = result.scalar()
            session.add(Products(
                name=name,
                description = description,
                price = price,
                size = size,
                type_id = type_id,
                photo_id = photo_id,
                language=language
            ))
        await session.commit()


async def main():
    await init_db()
    await insert_images()
    await insert_buildings()
    await insert_questions()
    await insert_answers()
    await insert_landmarks()
    await insert_types()
    await insert_products()
    await async_engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
