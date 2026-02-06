from pydantic import BaseModel
from custom_types.category_type import CategoryType

class CategoryBase(BaseModel):
    name: CategoryType
    class Config:
            from_attributes = True
            validate_by_name = True

class CategoryResponse(CategoryBase):
    pass
