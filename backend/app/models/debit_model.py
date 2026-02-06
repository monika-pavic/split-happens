from decimal import Decimal
from pydantic import BaseModel
from .user_model import UserReference

class DebitBase(BaseModel):
    user: UserReference
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True

class DebitReference(DebitBase):
    pass
