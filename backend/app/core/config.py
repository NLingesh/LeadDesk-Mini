from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False, extra="ignore")
    app_name: str = "LeadDesk Mini API"
    environment: Literal["development", "test", "production"] = "development"
    database_url: str = "sqlite:///./leaddesk.db"
    secret_key: str = Field("development-only-change-me-before-production", min_length=32)
    access_token_expire_minutes: int = Field(480, ge=1, le=10080)
    cors_origins: list[str] = ["http://localhost:5173"]
    admin_email: str = "admin@leaddesk.local"
    admin_password: str = "ChangeMe123!"

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_origins(cls, value: object) -> object:
        return value.split(",") if isinstance(value, str) else value


@lru_cache
def get_settings() -> Settings:
    return Settings()
