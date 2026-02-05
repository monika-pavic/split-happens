from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field
from typing import Optional
from models.user_model import InternalUserRef, UserResponse
from models.category_model import InternalCategory, CategoryResponse
from models.group_model import InternalGroupRef, GroupResponse
from models.debit_model import DebitResponse, InternalDebit
from models.custom_types import CategoryType
# Public DTOs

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
    category: CategoryType
    date: datetime
    group_id: int

class TransactionUpdate(BaseModel):
    purpose: Optional[str] = None
    amount: Optional[Decimal] = None
    date: Optional[datetime] = None
    user_id: Optional[int] = None
    category: Optional[CategoryType] = None

class TransactionResponse(TransactionBase):
    id: int
    category: CategoryResponse
    payer: UserResponse
    group: GroupResponse
    debits: list[DebitResponse] = Field(default_factory=list)

class TransactionDelete(BaseModel):
    id: int


#######################################

# Internal Transaction Models


class InternalTransactionBase(BaseModel):
    purpose: str
    amount: Decimal
    date: datetime
    payer: InternalUserRef
    category: InternalCategory
    group: InternalGroupRef
    debits: list[InternalDebit] = Field(default_factory=list)

    class Config:
        from_attributes = True
        validate_by_name = True


class InternalTransaction(InternalTransactionBase):
    id: int



class InternalTransactionCreate(InternalTransactionBase):
    pass


class InternalTransactionUpdate(BaseModel):
    purpose: Optional[str] = None
    amount: Optional[Decimal] = None
    date: Optional[datetime] = None
    payer: Optional[InternalUserRef] = None
    category: Optional[InternalCategory] = None
    group: Optional[InternalGroupRef] = None
