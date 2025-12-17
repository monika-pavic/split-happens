from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel

class TransactionBase(BaseModel):
    id: int
    purpose: str
    amount: Decimal
    datum: datetime
    user_id : int
    category_id: int
    class Config:
        from_attributes = True
        validate_by_name = True

class TransactionCreate(TransactionBase):
    
   # Not defined will be for creating transaction

    pass


class TransactionResponse(TransactionBase):
    
    # Not defined will be for responses with ID
    
    id: int