from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel
from typing import Optional

from typing import List, Optional

class TransactionBase(BaseModel):
    purpose: str
    amount: Decimal
    date: datetime
    #participants : list[int] # change to list of users
    #class config may not be of use
    class Config:
        from_attributes = True
        validate_by_name = True

class TransactionCreate(TransactionBase):
    user_id : int
    category_id: int
    group_id: int

class Transaction_Calculation(BaseModel):
    user_id: int
    amount: Decimal
    group_id: int
    transaction_participants: List[int]
    transaction_id: int

class TransactionUpdate(BaseModel):
    purpose: Optional[str] = None
    amount: Optional[str] = None
    date: Optional[datetime] = None
    user_id: Optional[int] = None
    category_id: Optional[int] = None

class TransactionResponse(TransactionBase):
    id: int
    category_id: int
    user_id: int

class TransactionDelete(BaseModel):
    id: int
