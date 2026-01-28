from pydantic import BaseModel

class CategoryBase(BaseModel):
    id: int
    name: str
    class Config:
            from_attributes = True
            validate_by_name = True

class CategoryCreate(CategoryBase):
    pass 

class CategoryResponse(CategoryBase):
    pass
