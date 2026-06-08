"""
Centralized application configuration.

All settings come from environment variables (loaded from .env in dev).
Using Pydantic gives us:
  - type validation (a wrong type fails at startup, not at runtime)
  - a single source of truth for config
  - autocomplete in the editor
"""
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Application
    app_name: str = "crypto-pipeline"
    app_env: str = "development"
    log_level: str = "INFO"

    # CoinGecko
    coingecko_base_url: str = "https://api.coingecko.com/api/v3"
    coingecko_timeout_seconds: int = 10

    # Ingestion
    ingestion_interval_seconds: int = 60
    csv_drop_folder: str = "./data/csv_drop"

    # Database
    database_url: str = "sqlite:///./data/crypto.db"

    # JWT
    jwt_secret_key: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60

    # Rate limiting
    rate_limit_per_minute: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,  # APP_NAME and app_name both map to app_name
    )


@lru_cache
def get_settings() -> Settings:
    """
    Cached settings instance. lru_cache means we read .env exactly once
    per process. This matters in tests and serverless environments.
    """
    return Settings()


# Convenience export — most modules will do: from app.core.config import settings
settings = get_settings()