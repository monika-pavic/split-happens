from typing import Optional
from .custom_types import Password

from pydantic import BaseModel, EmailStr
class UserBase(BaseModel):
    id: int
    email: EmailStr
    class Config:
            from_attributes = True
            validate_by_name = True

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: Password
    first_name: str
    last_name: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    firstname: Optional[str] = None
    lastname: Optional[str] = None
    password: Optional[Password] = None

class UserResponse(UserBase):
    username: str
    first_name: str
    last_name: str

class UserReference(BaseModel):
    id: int
    email: EmailStr
    username: str

class UserDelete(BaseModel):
    id: int