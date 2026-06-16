from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.config import get_settings

engine = create_async_engine(
    get_settings().db_url, connect_args={"check_same_thread": False}, echo=True
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


# Ensures a single session per request
async def get_session():
    async with AsyncSessionLocal() as session:
        yield session
