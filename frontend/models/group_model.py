from pydantic import BaseModel

class GroupBase(BaseModel):
    id: int
    title: str
    
    class Config:
        from_attributes = True
        validate_by_name = True


