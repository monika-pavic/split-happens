from pydantic import BaseModel

class GroupBase(BaseModel):
    id: int
    title: str
    password: str
    group_members: list
    class Config:
        from_attributes = True
        validate_by_name = True


