from typing import Literal

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    MODE: Literal["DEV", "TEST", "PROD"]
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str

    TEST_DB_HOST: str | None = None
    TEST_DB_PORT: int | None = None
    TEST_DB_USER: str | None = None
    TEST_DB_PASS: str | None = None
    TEST_DB_NAME: str | None = None

    AUTH_SECRET_KEY: str
    AUTH_ALGORITHM: str

    model_config = SettingsConfigDict(env_file=".env")

    @model_validator(mode="after")
    def validate_test_database_settings(self):
        if self.MODE == "TEST":
            test_database_fields = (
                "TEST_DB_HOST",
                "TEST_DB_PORT",
                "TEST_DB_USER",
                "TEST_DB_PASS",
                "TEST_DB_NAME",
            )
            missing_fields = [
                field
                for field in test_database_fields
                if getattr(self, field) is None
            ]
            if missing_fields:
                raise ValueError(
                    "Missing test database settings: " + ", ".join(missing_fields)
                )
        return self

    @property
    def DATABASE_URL(self):
        return (
            f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )
    
    @property
    def TEST_DATABASE_URL(self):
        if any(
            value is None
            for value in (
                self.TEST_DB_HOST,
                self.TEST_DB_PORT,
                self.TEST_DB_USER,
                self.TEST_DB_PASS,
                self.TEST_DB_NAME,
            )
        ):
            raise ValueError("Test database settings are not configured")
        return (
            f"postgresql+asyncpg://{self.TEST_DB_USER}:{self.TEST_DB_PASS}"
            f"@{self.TEST_DB_HOST}:{self.TEST_DB_PORT}/{self.TEST_DB_NAME}"
        )
    
    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_USER: str
    SMTP_PASS: str


    REDIS_HOST: str
    REDIS_PORT: int







settings = Settings() # type: ignore
