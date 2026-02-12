from decimal import Decimal
from pydantic import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user_model import UserReference
    from .group_model import GroupReference



class BalanceBase(BaseModel):
    """Base balance model for user's financial position in a group.
    
    amount: Decimal value of what user owes (positive) or is owed (negative) in the group.
    Precision: cents accuracy required for monetary calculations."""
    amount: Decimal
    class Config:
            from_attributes = True
            validate_by_name = True

class BalanceResponse(BalanceBase):
    """Full balance response with user and group context.
    
    Includes references to both the user and group involved in this balance record.
    Used to display what a specific user owes/is owed in a specific group."""
    user: "UserReference"
    group: "GroupReference"


class BalanceReference(BalanceResponse):
    """Lightweight balance reference for nested responses.
    
    Contains full balance information with user details for embedding in larger responses."""
    user: "UserReference"

