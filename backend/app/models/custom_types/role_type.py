from enum import Enum
from typing import Literal, TypeAlias


PublicUserRole: TypeAlias = Literal["user", "admin"]

class UserRole(Enum):
    ADMIN = 1
    USER = 2


def to_public_user_role(role: "UserRole | None") -> PublicUserRole:
    if role == UserRole.ADMIN:
        return "admin"
    return "user"

class GroupRole(Enum):
    GROUP_MEMBER = 1
    GROUP_ADMIN = 2