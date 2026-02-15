from decimal import Decimal
from pydantic import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user_model import UserReference
    from .group_model import GroupReference



class BalanceBase(BaseModel):
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True

class BalanceResponse(BalanceBase):
    group_id: int
    user_id: int
    amount: Decimal


class BalanceReference(BalanceResponse):
    user: UserReference

