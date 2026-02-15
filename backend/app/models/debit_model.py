from decimal import Decimal
from pydantic import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user_model import UserReference

class DebitBase(BaseModel):
    """Expense split debit portion for a single user in a transaction.
    
    Represents how much of an expense is owed by this user (amount).
    Used in transaction context to track individual expense allocations."""
    user: UserReference
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True

class DebitReference(DebitBase):
    """Lightweight debit reference for nested responses."""
    pass


class DebitCreate(BaseModel):
    """Model for creating debit records during transaction expense allocation.
    
    Used internally by TransactionService and CalculationService to create
    individual expense splits for each transaction participant."""
    amount: Decimal
    transaction_id: int
    user_id: int


