from pydantic import BaseModel
from backend.app.models.custom_types import CategoryType

class CategoryBase(BaseModel):
    name: CategoryType

    class Config:
        from_attributes = True
        validate_by_name = True
