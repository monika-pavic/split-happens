from pydantic import BaseModel, Field
from typing import Optional
from models.custom_types import GroupRole
from models.user_model import InternalUserRef

# Public DTOs

class GroupBase(BaseModel):
    id: int
    title: str
    password: str
    group_members: list
    #commented out for creating test data!!!
    #transaction_group: list
    class Config:
       from_attributes = True
       validate_by_name = True

class GroupCreate(BaseModel):
    title: str
    password: str
    group_members: list[int]

class GroupUpdate(BaseModel):
    title:  Optional[str] = None
    password: Optional[str] = None
    group_members: Optional[list] = None

class GroupResponse(GroupBase):
    userbalance: Optional[float] = 0.0

class GroupMember(BaseModel):
    user_id: int
    group_role: GroupRole = GroupRole.GROUP_MEMBER



#######################################

# Internal Group Models


class InternalGroupBase(BaseModel):
    title: str
    password: str
    members: list["InternalGroupMember"] = Field(default_factory=list)

    class Config:
       from_attributes = True
       validate_by_name = True


class InternalGroup(InternalGroupBase):
    id: int


class InternalGroupCreate(InternalGroupBase):
    pass


class InternalGroupUpdate(BaseModel):
    title: Optional[str] = None
    password: Optional[str] = None
    members: Optional[list["InternalGroupMember"]] = None


class InternalGroupRef(BaseModel):
    id: int
    title: Optional[str] = None

    class Config:
       from_attributes = True
       validate_by_name = True


class InternalGroupMember(BaseModel):
    user: InternalUserRef
    group_role: GroupRole = GroupRole.GROUP_MEMBER