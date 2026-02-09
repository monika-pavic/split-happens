from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field
from .custom_types.category_type import CategoryType
from typing import Optional


from .debit_model import DebitReference
from .user_model import UserReference
from .group_model import GroupReference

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

class TransactionCreate(BaseModel):
    date: datetime
    purpose: str
    amount: Decimal
    category: CategoryType
    payer_id: int
    group_id: int
    participants: list[int]


class TransactionUpdate(BaseModel):
    purpose: Optional[str] = None
    amount: Optional[Decimal] = None
    participants: Optional[list[int]] = None
    date: Optional[datetime] = None
    category: Optional[CategoryType] = None


class TransactionResponse(TransactionBase):
    payer: UserReference
    participants: list[UserReference]
    group: GroupReference
    debits: list[DebitReference]


class TransactionDelete(BaseModel):
    id: int
