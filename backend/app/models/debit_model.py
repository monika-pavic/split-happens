from typing import Optional
from decimal import Decimal
from pydantic import BaseModel
from models.user_model import InternalUserRef, UserResponse

# Public DTOs
class DebitBase(BaseModel):
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True

class DebitCreate(DebitBase):
    transaction_id: int
    user_id: int

class DebitUpdate(BaseModel):
    amount: Optional[Decimal] = None

class DebitResponse(DebitBase):
    id: int
    transaction_id: int
    user: UserResponse

class TotalDebtResponse(BaseModel):
    user_id: int
    total_debt: Decimal


#######################################

# Internal Debit Models


class InternalDebitBase(BaseModel):
    amount: Decimal
    transaction: "InternalTransactionRef"
    user: InternalUserRef

    class Config:
            from_attributes = True
            validate_by_name = True


class InternalDebit(InternalDebitBase):
    id: int


class InternalDebitCreate(InternalDebitBase):
    pass


class InternalDebitUpdate(BaseModel):
    amount: Optional[Decimal] = None


class InternalTransactionRef(BaseModel):
    id: int

    class Config:
            from_attributes = True
            validate_by_name = True