from pydantic import BaseModel
from decimal import Decimal
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user_model import UserReference


class DebitBase(BaseModel):
    user: UserReference
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True