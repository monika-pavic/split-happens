from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from .custom_types.category_type import CategoryType
from typing import Optional

from .debit_model import DebitReference
from .user_model import UserReference
from .group_model import GroupReference


class Transaction_Calculation(BaseModel):
    """
    Internal model for transaction calculations (used by DebitService).
    Contains only information needed to calculate debits and update balances.
    - transaction_id: unique transaction identifier
    - amount: total expense amount
    - user_id: the payer (gets credited)
    - transaction_participants: all users in expense split (including payer)
    """
    transaction_id: int
    amount: Decimal
    user_id: int  # The payer
    transaction_participants: list[int]  # All participants including payer


class TransactionBase(BaseModel):
    """Base transaction model with core fields and database configuration."""
    id: int
    date: datetime
    purpose: str
    amount: Decimal
    category_id: int

    class Config:
        from_attributes = True
        validate_by_name = True
        populate_by_name = True


class TransactionCreate(BaseModel):
    """
    Model for creating a new transaction.
    - date: when expense occurred
    - category: expense type (Enum)
    - payer_id: user who paid
    - group_id: which group to assign to
    - participants: list of user IDs to split expense among
    """
    date: datetime
    purpose: str
    amount: Decimal
    category: CategoryType
    payer_id: int
    group_id: int
    participants: list[EmailStr]


class TransactionUpdate(BaseModel):
    """
    Model for updating transaction details.
    All fields optional - only provided fields are updated.
    WARNING: Changing participants/amount triggers debit recalculation.
    """
    purpose: Optional[str] = None
    amount: Optional[Decimal] = None
    participants: Optional[list[int]] = None
    date: Optional[datetime] = None
    category: Optional[CategoryType] = None


class TransactionResponse(TransactionBase):
    """
    Full transaction response with all details and relationships.
    Includes: payer info, participant list, group, and linked debits.
    """
    user: UserReference
    participants: list[UserReference]
    group: GroupReference
    debits: list[DebitReference]


class TransactionDelete(BaseModel):
    """Model for delete operations (typically used internally)."""
    id: int


# Rebuild forward references for circular dependencies
TransactionResponse.model_rebuild()