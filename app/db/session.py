from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///app/db/database.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)


class Base(DeclarativeBase):
    pass


# from sqlalchemy.ext.asyncio import create_async_engine
# from sqlmodel import SQLModel
# from sqlmodel.ext.asyncio.session import AsyncSession

# db_url = "sqlite+aiosqlite:///app/db/database.db"

# engine = create_async_engine(db_url, connect_args={"check_same_thread": False}, echo=True)

# # Ensures a single session per request
# async def get_session():
#     async with AsyncSession(engine) as session:
#         yield session
