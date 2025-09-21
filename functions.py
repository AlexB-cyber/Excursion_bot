from sqlalchemy import select, insert, func, update

from databases.database3 import async_session, Users, Cart, Orders

async def get_user_language(tg_id):
    async with async_session() as session:
        language = await session.execute(select(Users.language).where(Users.tg_id == tg_id))
        return language.scalar()