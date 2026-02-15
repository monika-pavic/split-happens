from decimal import Decimal
from pydantic import BaseModel
from datetime import datetime
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from .group_model import GroupReference
    from .user_model import UserReference


class SettlementBase(BaseModel):
    """Base settlement model with minimal required fields."""
    amount: Decimal

    class Config:
        from_attributes = True
        validate_by_name = True


class SettlementCreate(BaseModel):
    """
    Model for creating new settlements in database.
    Only requires IDs (not full user/group references).
    Used internally by SettlementService after calculations.
    """
    group_id: int
    payer_id: int
    receiver_id: int
    amount: Decimal


class SettlementResponse(SettlementBase):
    """
    Full settlement response with all details and references (sent to API clients).
    Includes: unique ID, timestamps (created/paid), payment status, and related user/group info.
    - is_paid: whether settlement has been marked as complete
    - date_paid: when settlement was marked paid (None if pending)
    """
    id: int
    group_id: int
    payer_id: int
    receiver_id: int
    date_created: datetime
    date_paid: Optional[datetime]
    is_paid: bool

    # References to related entities (lazy-loaded from database)
    group: Optional["GroupReference"] = None
    payer: Optional["UserReference"] = None
    receiver: Optional["UserReference"] = None

    class Config:
        from_attributes = True


class SettlementReference(SettlementResponse):
    """
    Lightweight settlement reference (identical to SettlementResponse for now).
    Used when embedding settlements in other responses.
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