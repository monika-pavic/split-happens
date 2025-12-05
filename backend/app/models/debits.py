from decimal import Decimal
from pydantic import BaseModel
from typing import List, Optional


class DebitBase(BaseModel):
    amount: Decimal
    

class DebitCreate(DebitBase):
    transaction_id: int
    user_id: int

class DebitResponse(DebitBase):
    id: int
    transaction_id : int
    user_id : int

    class Config:
        from_attributes = True

        