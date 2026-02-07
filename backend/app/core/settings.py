from __future__ import annotations

import secrets
from os import environ
from dataclasses import dataclass, field
from functools import lru_cache
from typing import Optional
from dotenv import load_dotenv


@dataclass(slots=True, frozen=True)
class AppConfig:

    APP_NAME: str = "SPLIT_HAPPENS"
    API_VERSION_PATH: str = "/api/v1"
    DEBUG: bool = False
    DEBUG_SQL: bool = False

    DATABASE_URL: Optional[str] = None
    DATABASE_USER: str = field(init=False)
    DATABASE_PASSWORD: str = field(init=False)
    DATABASE_NAME: str = field(init=False)

    JWT_SECRET_KEY: str = field(init=False)
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    JWT_ISSUER: str = field(init=False)

    GROUP_ADMIN_ROLE_ID: int = 1
    GROUP_MEMBER_ROLE_ID: int = 2

    APP_ROLE_ADMIN_ID: int = 1
    APP_ROLE_USER_ID: int = 2
    
    def __post_init__(self) -> None:
        """
        Runs exactly once because AppConfig is created via a singleton factory.
        JWT_SECRET_KEY is generated once per process.
        """
        load_dotenv()

        # Required env vars
        object.__setattr__(self, "DATABASE_NAME", self._require_env("DATABASE_NAME"))
        object.__setattr__(self, "DATABASE_URL", self._require_env("DATABASE_URL"))
        object.__setattr__(self, "JWT_ISSUER", self._require_env("BACKEND_URL"))

        # JWT secret: generated ONCE per process
        object.__setattr__(self, "JWT_SECRET_KEY", secrets.token_urlsafe(32))

    @staticmethod
    def _require_env(key: str) -> str:
        value = environ.get(key)
        if not value:
            raise RuntimeError(f"Missing required environment variable: {key}")
        return value

@lru_cache(maxsize=1)
def get_config() -> AppConfig:
    return AppConfig()
