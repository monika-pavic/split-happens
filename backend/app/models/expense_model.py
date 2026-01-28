from pydantic import BaseModel
from datetime import datetime
from typing import List


class ExpenseCreate(BaseModel):
    payer_id: int
    participants: List[int]
    amount: float
    purpose: str
    category_id: int
    date: datetime
