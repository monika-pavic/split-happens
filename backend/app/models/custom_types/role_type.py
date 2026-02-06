from enum import Enum

class UserRole(Enum):
    ADMIN = "admin"
    USER = "user"

class GroupRole(Enum):
    GROUPADMIN = "group_admin"
    GROUPMEMBER = "group_member"