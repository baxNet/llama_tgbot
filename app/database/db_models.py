import asyncio

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from sqlalchemy import create_engine, Column, Integer, String, select
from sqlalchemy.orm import declarative_base, sessionmaker


Base = declarative_base()

engine = create_async_engine(
    "sqlite+aiosqlite:///demo.db",
    echo=True,
)

async_session = async_sessionmaker(bind=engine, expire_on_commit=False)

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    telegram_id = Column(Integer)
    free_requests = Column(Integer)

async def create_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def add_new_user(name, telegram_id, free_requests=0):
    pass

# Base.metadata.create_all(engine)

async def main():
    

    async with async_session() as session:
        # async with session.begin():
        #     new_user = User(name="Charlie", telegram_id=444555666)
        #     session.add(new_user)

        stmt = select(User).where(User.name == "Charlie")
        result = await session.execute(stmt)
        print(result.scalar_one().name)

if __name__ == '__main__':
    asyncio.run(main())











# def add_maria_and_oleg():
#     maria = User(
#         name='Maria',
#         telegram_id=46239743,
#     )

#     oleg = User(
#         name='Oleg',
#         telegram_id=14543735,
#     )
#     session.add_all([maria, oleg])
#     session.commit()

# def new_user():
#     name = input('Введите ваше имя: ')
#     telegram_id = int(input('Введите ваш телеграм айди: '))
#     user = User(
#         name=name,
#         telegram_id=telegram_id
#     )
#     session.add(user)
#     session.commit()

# users = session.query(User).all()
# for user in users:
#     print(user.id, user.name, user.telegram_id)

# maxon = session.query(User).filter_by(name='Максим').first()
# print(maxon.telegram_id)