from decimal import Decimal
from pydantic import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user_model import UserReference
    from .group_model import GroupReference


class BalanceBase(BaseModel):
    """
    Base balance model.

    amount:
        Positive  -> user owes money
        Negative  -> user should receive money
    """
    amount: Decimal

    class Config:
        from_attributes = True
        validate_by_name = True


class BalanceResponse(BalanceBase):
    """
    Minimal balance response.

    Used for simple UI display, e.g.:
    - current user balance in a group
    - balance list without joins
    """
    group_id: int
    user_id: int
    amount: Decimal


class BalanceDetailResponse(BalanceResponse):
    """
    Full balance response with user and group references.

    Used in detailed balance views.
    """
    user: "UserReference"
    group: "GroupReference"


class BalanceReference(BaseModel):
    """
    Lightweight balance reference for nested responses.
    """
    user_id: int
    amount: Decimal

    class Config:
        from_attributes = True
