from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.groups import Group
from exceptions import DatabaseOperationException, FailedToConvertGroupsException


class GroupOperations:
    @staticmethod
    def get_all_groups(db: Session) -> list[Group]:
        try:
            return db.execute(select(Group)).scalars().all()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e