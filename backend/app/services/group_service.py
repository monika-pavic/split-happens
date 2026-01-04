from sqlalchemy.orm import Session
from db.operations import GroupOperations
from models import GroupBase, GroupResponse, GroupCreate, GroupUpdate #GroupUpdate not implemented yet
from exceptions import FailedToConvertGroupsException, DatabaseOperationException
from pydantic import ValidationError as PydanticValidationError

class GroupService:
    def __init__(self, db: Session):
        self.db = db
    def get_all_groups(self) -> list[GroupBase]:
        database_groups = GroupOperations.get_all_groups(self.db)
        try:
           
            groups: list[GroupBase] = [GroupBase.from_orm(c) for c in database_groups]
        except PydanticValidationError as e:
            raise FailedToConvertGroupsException("Failed to convert database groups to pydantic model") from e

        return groups
    
    def get_group_by_id(self, group_id: int)-> GroupResponse | None:
        group = GroupOperations.get_group_by_id(self.db, group_id)
        if not group:
            return None

        return GroupResponse.from_orm(group)
    
    def create_new_group(self, group_data: GroupCreate) -> GroupResponse:
        try: 
            new_group = GroupOperations.create_new_group(self.db, group_data)
            return GroupResponse.from_orm(new_group)

        except PydanticValidationError as e:
            raise FailedToConvertGroupsException("Failed to conver created group to response model") from e
        
        except Exception as e:
            raise DatabaseOperationException( "Failed to create group") from e
        
