from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


def default_db_url():
    path = Path(__file__).resolve().parent / "db" / "database.db"
    return f"sqlite+aiosqlite:////{path}"


class Settings(BaseSettings):
    """
    If you want to enable writing data to the api with a key, make sure to include an
    .env file inside /app and set WRITE_KEY=(whatever you want). Otherwise the api will
    be read only.

    You can also replace the db_url in the same .env file, if you don't want to use the
    SQLite db I include in the project. DO NOT hardcode the real url here.

    If you want to add secrets of any kind, generate them with secrets.token_hex()
    """

    write_key: str | None = None
    db_url: str = default_db_url()
    model_config = SettingsConfigDict(env_file="app/.env")


@lru_cache
def get_settings():
    return Settings()
