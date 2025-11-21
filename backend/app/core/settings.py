from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from os import environ
from dotenv import load_dotenv

load_dotenv()

APP_NAME = environ.get("APP_NAME")
DATABASE_URL = environ.get("DATBASE_URL")
DATABASE_USER = environ.get("DATBASE_USER")
DATABASE_PASSWORD = environ.get("DATBASE_PASSWORD")
DATABASE_NAME = environ.get("DATBASE_NAME")

class Settings(BaseSettings):
    debug: bool = False
    debug_sql: bool = False

    @property
    def app_name(self) -> str:
        return APP_NAME

    @property
    def db_name(self) -> str:
        return DATABASE_NAME

    @property
    def db_user(self) -> str:
        return DATABASE_USER

    @property
    def db_password(self) -> str:
        return DATABASE_PASSWORD

    @property
    def db_url(self) -> str:
        return DATABASE_URL

settings = Settings()