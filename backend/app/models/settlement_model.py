from decimal import Decimal
from pydantic import BaseModel
from datetime import datetime
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from .group_model import GroupReference
    from .user_model import UserReference


class SettlementBase(BaseModel):
    amount: Decimal
    
    class Config:
        from_attributes = True
        validate_by_name = True


class SettlementCreate(BaseModel):
    """
    Used for creating new settlements in the database.
    Only requires IDs, not full references.
    """
    group_id: int
    payer_id: int
    receiver_id: int
    amount: Decimal


class SettlementResponse(SettlementBase):
    """
    Full settlement response with all details and references.
    Includes user and group information.
    """
    id: int
    group_id: int
    payer_id: int
    receiver_id: int
    date_created: datetime
    date_paid: Optional[datetime]
    is_paid: bool
    
    # References to related entities
    group: Optional["GroupReference"] = None
    payer: Optional["UserReference"] = None
    receiver: Optional["UserReference"] = None
    
    class Config:
        from_attributes = True


class SettlementReference(SettlementResponse):
    """
    Lightweight reference to a settlement.
    Includes all settlement details with optional references.
    """
    pass


class SettlementListItem(BaseModel):
    """
    Compact settlement info for list views.
    """
    id: int
    amount: Decimal
    payer_id: int
    receiver_id: int
    payer: Optional["UserReference"] = None
    receiver: Optional["UserReference"] = None
    is_paid: bool
    date_created: datetime
    
    class Config:
        from_attributes = True


class SettlementDetailResponse(SettlementResponse):
    """
    Detailed settlement response with full references for detail views.
    """
    group: "GroupReference"
    payer: "UserReference"
    receiver: "UserReference"
    
    class Config:
        from_attributes = True