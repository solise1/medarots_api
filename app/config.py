from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    write_key: str = "make_sure_its_in_env_file"

    model_config = SettingsConfigDict(env_file="app/.env")

@lru_cache
def get_settings():
    return Settings()
