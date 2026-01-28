from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel

class TransactionBase(BaseModel):
    purpose: str
    amount: Decimal
    date: datetime
    class Config:
        from_attributes = True
        validate_by_name = True