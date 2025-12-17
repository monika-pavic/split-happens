from sqlalchemy.orm import Session
from db.operations import GroupOperations
from models import GroupBase
from exceptions import FailedToConvertGroupsException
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