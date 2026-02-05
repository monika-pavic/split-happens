from pydantic import BaseModel
from models.custom_types import CategoryType

# Public DTOs

class CategoryBase(BaseModel):
    name: CategoryType
    class Config:
            from_attributes = True
            validate_by_name = True

class CategoryResponse(CategoryBase):
    pass

#######################################


class InternalCategory(CategoryBase):
     pass
