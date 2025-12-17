from pydantic import BaseModel, EmailStr
class UserBase(BaseModel):
    name: str
    email: EmailStr
    class Config:
            from_attributes = True
            validate_by_name = True

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int