from typing import Optional, TYPE_CHECKING
from pydantic import BaseModel, EmailStr
from .custom_types.role_type import GroupRole

if TYPE_CHECKING:
    from .balance_model import BalanceReference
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


class GroupMember(BaseModel):
    user: "UserReference"
    group_role: GroupRole = GroupRole.GroupMember

class GroupMemberAdd(BaseModel):
    user_email: EmailStr

class GroupMemberRemove(BaseModel):
    user_id: int

class GroupMemberUpdate(GroupMemberRemove):
    new_group_role: GroupRole

class GroupResponse(GroupBase):
    group_members: list[GroupMember]
    group_balances: list[dict] = []  # List of balance records (simplified for now)


class GroupReference(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True
        populate_by_name = True

class GroupDelete(BaseModel):
    group_id: int