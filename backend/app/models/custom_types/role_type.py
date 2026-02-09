from enum import Enum

class UserRole(Enum):
    Admin = "admin"
    User = "user"

class GroupRole(Enum):
    GroupAdmin = "group_admin"
    GroupMember = "group_member"
