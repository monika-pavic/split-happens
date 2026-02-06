from pydantic import BaseModel, EmailStr
from typing import Optional
from .balance_model import BalanceReference
from .custom_types import GroupRole
from .user_model import UserReference

class GroupBase(BaseModel):
    id: int
    title: str

    class Config:
       from_attributes = True
       validate_by_name = True


class GroupCreate(BaseModel):
    title: str
    group_members: list[EmailStr]


class GroupUpdate(BaseModel):
    group_id: Optional[int] = None
    title:  Optional[str] = None
    group_members: Optional[list[EmailStr]] = None


class GroupResponse(GroupBase):
    group_members: list[UserReference]
    group_balances: list[BalanceReference]


class GroupMember(BaseModel):
    user: UserReference
    group_role: GroupRole


class GroupReference(BaseModel):
    group_id: int
    title: str

class GroupDelete(BaseModel):
    group_id: int