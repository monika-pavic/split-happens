from pydantic import BaseModel

class GroupBase(BaseModel):
    id: int
    title: str
    password: str
    #commented out for creating test data!!!
    #group_members: list
    #transaction_group: list
    class Config:
       from_attributes = True
       validate_by_name = True



class GroupCreate(GroupBase):
    title: str
    password: str


class GroupUpdate(BaseModel):
    # not implemented yet

    pass


class GroupResponse(GroupBase):
    id: int