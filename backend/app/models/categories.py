from pydantic import BaseModel


class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass  # später erweitert, jetzt reicht name

class CategoryResponse(CategoryBase):
    id: int

    class Config:
        from_attributes = True
