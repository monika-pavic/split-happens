from typing import Optional
from decimal import Decimal
from pydantic import BaseModel
class Settlement(BaseModel):
    amount: Decimal
    group_id: int
    class Config:
            from_attributes = True
            validate_by_name = True

class Balance(BaseModel):
      user_id: int
      amount: Decimal

class SettlementResponse(Settlement):
      balances: list[Balance]

