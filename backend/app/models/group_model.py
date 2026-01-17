from pydantic import BaseModel

class GroupBase(BaseModel):
    id: int
    title: str
    password: str
    group_members: list
    #commented out for creating test data!!!
    #transaction_group: list
    class Config:
       from_attributes = True
       validate_by_name = True



class GroupCreate(BaseModel):
    title: str
    password: str
    group_members: list


class GroupUpdate(BaseModel):
    # not implemented yet

    pass


class GroupResponse(GroupBase):
    id: int