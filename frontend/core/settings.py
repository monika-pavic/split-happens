from __future__ import annotations
from os import environ
from dataclasses import dataclass, field
from functools import lru_cache
from dotenv import load_dotenv


@dataclass(slots=True, frozen=True)
class AppConfig:

    APP_NAME: str = "SPLIT_HAPPENS"
    API_VERSION_PATH: str = field(init=False)
    FLET_SECRET_KEY: str = field(init=False)
    DEBUG: bool = False
    BACKEND_URL: str = field(init=False)
    
    def __post_init__(self) -> None:
        """
        Runs exactly once because AppConfig is created via a singleton factory.
        """
        load_dotenv()

        # Required env vars
        object.__setattr__(self, "API_VERSION_PATH", self._require_env("API_VERSION_PATH"))
        object.__setattr__(self, "BACKEND_URL", self._require_env("BACKEND_URL"))
        object.__setattr__(self, "FLET_SECRET_KEY", self._require_env("FLET_SECRET_KEY"))

    @staticmethod
    def _require_env(key: str) -> str:
        value = environ.get(key)
        if not value:
            raise RuntimeError(f"Missing required environment variable: {key}")
        return value

@lru_cache(maxsize=1)
def get_config() -> AppConfig:
    return AppConfig()
