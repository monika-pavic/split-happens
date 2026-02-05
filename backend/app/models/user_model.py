from typing import Optional
from models.custom_types import Password, UserRole, PublicUserRole


from pydantic import BaseModel, EmailStr

# Public DTOs

class UserBase(BaseModel):
    id: int
    email: EmailStr
    class Config:
            from_attributes = True
            validate_by_name = True

class UserResponse(UserBase):
    username: str
    firstname: str
    lastname: str
    role: PublicUserRole

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: Password
    firstname: str
    lastname: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    password: Optional[Password] = None
    current_password: Optional[Password] = None

#######################################

# Internal User Models
class InternalUserBase(BaseModel):
    username: str
    email: EmailStr
    firstname: str
    lastname: str
    is_active: bool = True
    # Default role is user
    role_id: UserRole = UserRole.USER

    class Config:
        from_attributes = True
        validate_by_name = True


class InternalUser(InternalUserBase):
    id: int
    password_hash: str


class InternalUserCreate(InternalUserBase):
    password_hash: str


class InternalUserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    password_hash: Optional[str] = None
    is_active: Optional[bool] = None
    role_id: Optional[UserRole] = None


class InternalUserRef(BaseModel):
    id: int
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    role_id: Optional[UserRole] = None

    class Config:
        from_attributes = True
        validate_by_name = True
