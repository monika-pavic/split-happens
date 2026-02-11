from pydantic import BaseModel
from typing import Optional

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

class GroupListResponse(BaseModel):
    id: int
    title: str

class MyGroupResponse(BaseModel):
    id: int
    title: str
    member_count: int
    userbalance: float = 0.0

    class Config:
        from_attributes = True

class GroupMember(BaseModel):
    user_id: int
    group_role: Optional[str] = "member"

class GroupAdmin(BaseModel):
    user_id: int