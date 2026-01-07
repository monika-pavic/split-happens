from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel

class TransactionBase(BaseModel):
    id: int
    purpose: str
    amount: Decimal
    date: datetime
    user_id : int
    category_id: int
    group_id: int
    #participants : list[int] # change to list of users
    #class config may not be of use
    class Config:
        from_attributes = True
        validate_by_name = True

class TransactionCreate(BaseModel):
    purpose: str
    amount: Decimal
    date: datetime
    user_id : int
    category_id: int
    group_id: int
    #participants : list[int] # change to list of users
    #class config may not be of use
    class Config:
        from_attributes = True
        validate_by_name = True

class TransactionDelete(BaseModel):
    id: int


class TransactionResponse(TransactionBase):
    id: int