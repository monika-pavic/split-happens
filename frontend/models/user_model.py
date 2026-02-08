from pydantic import BaseModel
from backend.app.models.user_model import *


class CategoryBase(BaseModel):
    email: EmailStr
    class Config:
        from_attributes = True
        validate_by_name = True


