from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel
from backend.app.models.transaction_model import *

class TransactionBase(BaseModel):
    id: int
    date: datetime
    purpose: str
    amount: Decimal
    category_id: CategoryType = Field(alias="category_type")
    class Config:
        from_attributes = True
        validate_by_name = True
        populate_by_name = True