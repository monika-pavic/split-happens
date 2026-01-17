from typing import Optional
from decimal import Decimal
from pydantic import BaseModel
class DebitBase(BaseModel):
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True

class DebitCreate(DebitBase):
    transaction_id: int
    user_id: int

class DebitUpdate(BaseModel):
    amount: Optional[Decimal] = None

class DebitResponse(DebitBase):
    id: int
    transaction_id: int
    user_id: int

class TotalDebtResponse(BaseModel):
    user_id: int
    total_debt: Decimal