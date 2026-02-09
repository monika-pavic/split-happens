from decimal import Decimal
from pydantic import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .group_model import GroupReference
    from .user_model import UserReference


class SettlementBase(BaseModel):
    amount: Decimal
    class Config:
        from_attributes = True
        validate_by_name = True


class SettlementResponse(SettlementBase):
    group: GroupReference
    payer: UserReference
    receiver: UserReference


class SettlementCreate(SettlementBase):
    group_id: int
    payer_id: int
    receiver_id: int