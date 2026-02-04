from typing import Optional
from models.custom_types import Password

from pydantic import BaseModel, EmailStr
class UserBase(BaseModel):
    email: EmailStr
    class Config:
            from_attributes = True
            validate_by_name = True


class UserInternal(BaseModel):
    id: int
    username: str
    email: EmailStr
    password_hash: str
    is_active: bool
    role_id: int

    class Config:
        from_attributes = True
        validate_by_name = True


class UserCreateInternal(BaseModel):
    username: str
    email: EmailStr
    password_hash: str
    firstname: str
    lastname: str
    is_active: bool = True
    role_id: int = 1


class UserUpdateInternal(BaseModel):
    email: Optional[EmailStr] = None
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    password_hash: Optional[str] = None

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

class UserResponse(UserBase):
    id: int