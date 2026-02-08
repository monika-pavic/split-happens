from decimal import Decimal
from pydantic import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from backend.app.models.user_model import UserReference
    from backend.app.models.group_model import GroupReference



class BalanceBase(BaseModel):
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True

class BalanceResponse(BalanceBase):
     user: UserReference
     group: GroupReference


class BalanceReference(BalanceResponse):
    user: UserReference
