from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel

class TransactionBase(BaseModel):
    purpose: str
    amount: Decimal
    datum: datetime
    user_id : int
    category_id: int
    #group_id: int
    #participants : list[int] # change to list of users
    #class config may not be of use
    class Config:
        from_attributes = True
        validate_by_name = True

class TransactionCreate(TransactionBase):
    
   # Not defined will be for creating transaction

    pass

class TransactionDelete(TransactionBase):
    pass


class TransactionResponse(TransactionBase):
    
    # Not defined will be for responses with ID
    
    id: int