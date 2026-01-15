from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.groups import Group
from models import GroupCreate, GroupUpdate
from exceptions import DatabaseOperationException


class GroupOperations:
    @staticmethod
    def get_all_groups(db: Session) -> list[Group]:
        try:
            return db.execute(select(Group)).scalars().all()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    @staticmethod
    def get_group_by_id(db: Session, group_id: int) -> Group | None:
        try:
            return db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    @staticmethod
    def create_new_group(db: Session, group_data: GroupCreate) -> Group:
        try:
            new_group = Group(
                title=group_data.title,
                password=group_data.password,
                group_members = group_data.group_members,
                transaction_group = [] # empty upon creating new group, no transactions yet
            )

            db.add(new_group)
            db.commit()
            db.refresh(new_group)

            return new_group
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to create new group"
            ) from e

    @staticmethod
    def update_group(db: Session, group_id: int, group_data: GroupUpdate) -> Group:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                return None

            # nur Felder setzen, die nicht None sind
            if group_data.title is not None:
                group.titel = group_data.titel
            if group_data.password is not None:
                group.password = group_data.password
            if group_data.group_members is not None:
                group.group_members = group_data.group_members

            db.commit()
            db.refresh(group)
            return group

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to update group"
            ) from e

    @staticmethod
    def delete_group(db: Session, group_id: int) -> bool:
        try:
            group = db.execute(
                select(Group).where(Group.id == group_id)
            ).scalar_one_or_none()

            if not group:
                return False

            db.delete(group)
            db.commit()
            return True

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to delete group"
            ) from e
