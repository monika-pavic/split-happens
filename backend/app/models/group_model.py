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
    
   # Implement me, for creating groups

    pass


class GroupResponse(GroupBase):
    
    # Implement me, for responses with Group-ID
    
    id: int