from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

from .debit_model import DebitReference
from .user_model import UserReference
from .group_model import GroupReference
from .custom_types import CategoryType

class TransactionBase(BaseModel):
    id: int
    date: datetime
    purpose: str
    amount: Decimal
    category_id: CategoryType
    class Config:
        from_attributes = True
        validate_by_name = True

class TransactionCreate(TransactionBase):
    payer_id: int
    group_id: int
    participants: list[EmailStr]


class TransactionUpdate(BaseModel):
    purpose: Optional[str] = None
    amount: Optional[Decimal] = None
    participants: Optional[list[EmailStr]] = None
    date: Optional[datetime] = None
    category: Optional[CategoryType] = None


class TransactionResponse(TransactionBase):
    payer: UserReference
    participants: list[UserReference]
    group: GroupReference
    debits: list[DebitReference]


class TransactionDelete(BaseModel):
    id: int
