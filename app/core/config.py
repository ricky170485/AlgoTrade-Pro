from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AlgoTrade Pro"
    app_version: str = "0.1.0"
    app_env: str = "development"

    log_level: str = "INFO"

    kite_api_key: str = ""
    kite_api_secret: str = ""

    webhook_secret: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()