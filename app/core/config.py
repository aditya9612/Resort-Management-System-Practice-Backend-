
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL, make_url


class Settings(BaseSettings):
    APP_NAME: str = "Resort Management System API"

    DATABASE_HOST: str = "127.0.0.1"
    DATABASE_PORT: int = 3306
    DATABASE_USER: str = ""
    DATABASE_PASSWORD: str = ""
    DATABASE_NAME: str = ""

    # Read DATABASE_URL from .env
    DATABASE_URL_ENV: str | None = Field(
        default=None,
        validation_alias="DATABASE_URL",
    )

    SQLALCHEMY_DATABASE_URL: str | None = None

    # JWT settings
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def DATABASE_URL(self):
        raw_url = (
            self.SQLALCHEMY_DATABASE_URL
            or self.DATABASE_URL_ENV
        )

        if raw_url:
            return make_url(raw_url)

        if (
            not self.DATABASE_USER
            or not self.DATABASE_PASSWORD
            or not self.DATABASE_NAME
        ):
            return URL.create(
                drivername="sqlite",
                database="./resort_management.db",
            )

        return URL.create(
            drivername="mysql+pymysql",
            username=self.DATABASE_USER,
            password=self.DATABASE_PASSWORD,
            host=self.DATABASE_HOST,
            port=self.DATABASE_PORT,
            database=self.DATABASE_NAME,
        )


settings = Settings()
