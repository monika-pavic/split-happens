from pydantic import BaseModel
from backend.app.models.settlement_model import*

class SettlementBase(BaseModel):
    amount: Decimal
    class Config:
        from_attributes = True
        validate_by_name = True


# not sure if this is needed:

class SettlementResponse(SettlementBase):
    group: GroupReference
    payer: UserReference
    receiver: UserReference


class SettlementCreate(SettlementBase):
    group_id: int
    payer_id: int
    receiver_id: int