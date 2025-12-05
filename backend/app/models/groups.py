from pydantic import BaseModel
from typing import List, Optional

class GroupBase(BaseModel):
    title: str
    password: str

class GroupCreate(GroupBase):
    name: str


class GroupResponse(GroupBase):
    id: int
    name: str
    members: List[int] = []

    class Config:
        from_attributes = True