from __future__ import annotations

import secrets
from enum import Enum
from pathlib import Path
from os import environ
from dataclasses import dataclass, field
from functools import lru_cache
from typing import Optional
from dotenv import load_dotenv


class LogLevel(str, Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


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
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    JWT_ISSUER: str = field(init=False)

    GROUP_ADMIN_ROLE_ID: int = 1
    GROUP_MEMBER_ROLE_ID: int = 2

    APP_ROLE_ADMIN_ID: int = 1
    APP_ROLE_USER_ID: int = 2

    LOG_LEVEL: LogLevel = field(init=False)
    LOG_FILE: str = field(init=False)
    
    def __post_init__(self) -> None:
        """
        Runs exactly once because AppConfig is created via a singleton factory.
        JWT_SECRET_KEY is loaded from environment or generated once per process.
        """
        load_dotenv()

        # Required env vars
        object.__setattr__(self, "DATABASE_NAME", self._require_env("DATABASE_NAME"))
        object.__setattr__(self, "DATABASE_URL", self._require_env("DATABASE_URL"))
        object.__setattr__(self, "JWT_ISSUER", self._require_env("BACKEND_URL"))

        # JWT secret: from env or generate once per process
        jwt_secret = environ.get("JWT_SECRET_KEY")
        if not jwt_secret:
            jwt_secret = secrets.token_urlsafe(32)
        object.__setattr__(self, "JWT_SECRET_KEY", jwt_secret)

        # Logging
        raw_log_level = environ.get("LOG_LEVEL", "INFO").upper()
        try:
            object.__setattr__(self, "LOG_LEVEL", LogLevel(raw_log_level))
        except ValueError as e:
            allowed = ", ".join(level.value for level in LogLevel)
            raise RuntimeError(
                f"Invalid LOG_LEVEL={raw_log_level!r}. Allowed: {allowed}"
            ) from e
        default_log_file = (
            Path(__file__).resolve().parents[2] / ".logs" / "backend.log"
        )  # backend/.logs/backend.log
        object.__setattr__(self, "LOG_FILE", environ.get("LOG_FILE", str(default_log_file)))

    @staticmethod
    def _require_env(key: str) -> str:
        value = environ.get(key)
        if not value:
            raise RuntimeError(f"Missing required environment variable: {key}")
        return value

@lru_cache(maxsize=1)
def get_config() -> AppConfig:
    return AppConfig()
