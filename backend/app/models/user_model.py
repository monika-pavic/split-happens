from typing import Optional
from .custom_types import Password

from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    """Base user model with ID and email (used for object identity)."""
    id: int
    email: EmailStr

    class Config:
        from_attributes = True
        validate_by_name = True


class UserCreate(BaseModel):
    """Model for creating a new user account with all required fields."""
    username: str
    email: EmailStr
    password: Password  # Custom type: validates password strength
    firstname: str
    lastname: str


class UserUpdate(BaseModel):
    """Model for updating user profile; all fields optional."""
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    password: Optional[Password] = None


class UserResponse(UserBase):
    """Full user response sent to API clients with personal details."""
    username: str
    first_name: str
    last_name: str


class UserReference(BaseModel):
    """Lightweight user reference for nested responses (minimal info needed to identify user)."""
    id: int
    email: EmailStr
    username: str


class UserDelete(BaseModel):
    """Model for delete operations (typically used internally for confirmation)."""
    id: int