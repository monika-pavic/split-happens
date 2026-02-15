from enum import Enum

class UserRole(Enum):
    """System-wide user role enumeration.
    
    Admin: System administrator with privilege over all groups and data
    User: Regular user with standard permissions"""
    Admin = "admin"
    User = "user"

class GroupRole(Enum):
    """Group-specific user role enumeration.
    
    GroupAdmin: Administrator for a specific group (can manage members, remove group)
    GroupMember: Regular member in a group with expense tracking permissions"""
    GroupAdmin = "group_admin"
    GroupMember = "group_member"