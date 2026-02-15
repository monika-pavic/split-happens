from typing import Optional, TYPE_CHECKING
from pydantic import BaseModel, EmailStr
from .custom_types.role_type import GroupRole

if TYPE_CHECKING:
    from .user_model import UserReference


class GroupBase(BaseModel):
    """Base group model with ID and title (used for object identity)."""
    id: int
    title: str

    class Config:
        from_attributes = True
        validate_by_name = True


class GroupCreate(BaseModel):
    """
    Model for creating a new group.
    - title: group name
    - group_members: initial members as email addresses (creator is added automatically as admin)
    """
    title: str
    group_members: list[EmailStr]


class GroupUpdate(BaseModel):
    """
    Model for updating group details.
    - group_id: which group to update (optional, can be inferred from URL)
    - title: new group name (optional)
    - group_members: new member list by email; replaces existing members (optional)
    """
    group_id: Optional[int] = None
    title: Optional[str] = None
    group_members: Optional[list[EmailStr]] = None


class GroupListResponse(BaseModel):
    """Lightweight group response for list endpoints (minimal info)."""
    id: int
    title: str


class MyGroupResponse(BaseModel):
    """
    User's group summary with computed fields.
    - member_count: how many users in group
    - userbalance: user's balance in this group (what they owe/are owed)
    """
    id: int
    title: str
    member_count: int
    userbalance: float # change to decimal later, but for now we can use float for simplicity


class GroupMember(BaseModel):
    """Model representing a user's membership in a group with their role."""
    user: "UserReference"
    group_role: GroupRole = GroupRole.GroupMember


class GroupMemberAdd(BaseModel):
    """Request model for adding members to a group (by email address)."""
    user_email: EmailStr


class GroupMemberRemove(BaseModel):
    """Request model for removing/managing members in a group (by user ID)."""
    user_id: int


class GroupMemberUpdate(GroupMemberRemove):
    """Model for updating a member's role in a group (upgrade/downgrade)."""
    new_group_role: GroupRole


class GroupResponse(GroupBase):
    """
    Full group response with all members and balance information.
    Includes: all GroupMembers with roles, and balance records for each user.
    """
    group_members: list[GroupMember]
    group_balances: list[dict] = []  # List of balance records (simplified for now)


class GroupReference(BaseModel):
    """Lightweight group reference for nested responses (minimal info needed to identify group)."""
    id: int
    title: str

    class Config:
        from_attributes = True
        populate_by_name = True

class GroupDelete(BaseModel):
    group_id: int