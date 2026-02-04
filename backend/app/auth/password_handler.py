from __future__ import annotations
from typing import Protocol
from models.custom_types import Password
import bcrypt


class PasswordHasher(Protocol):
    def hash_password(self, password: Password) -> str: ...

    def verify_password(self, plain_password: str, password_hash: str) -> bool: ...


class BcryptPasswordHasher:
    def hash_password(self, password: Password) -> str:
        raw = password.get_secret_value().encode("utf-8")
        return bcrypt.hashpw(raw, bcrypt.gensalt()).decode("utf-8")

    def verify_password(self, plain_password: str, password_hash: str) -> bool:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            password_hash.encode("utf-8"),
        )
