from pydantic import BaseModel
from datetime import datetime

class TransactionBase(BaseModel):
    amount: int
    purpose: str
    datum: datetime

class TransactionCreate(TransactionBase):
    category_id: int | None = None
    user_id: int
    datum : datetime
    
#oder einfach pass (im not sure)

class TransactionResponse(TransactionBase):
    id: int
    user_id: int
    category_id: int
    datum: datetime

    class Config:
        from_attributes = True

        