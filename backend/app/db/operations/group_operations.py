from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.groups import Group
from db.schemas.association_tables import group_members
from db.schemas.users import User
from models import GroupCreate, GroupUpdate
from exceptions import DatabaseOperationException
from models import GroupMember


class GroupOperations:
    @staticmethod
    def get_all_groups(db: Session) -> list[Group]:
        try:
            groups = db.execute(select(Group)).scalars().all()
            return list(groups)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        

class GroupOperations:

    @staticmethod
    def get_groups_for_user(db: Session, user_id: int):
        return (
            db.query(Group)
            .join(group_members)
            .filter(group_members.c.user_id == user_id)
            .all())

    @staticmethod
    def get_group_by_id(db: Session, group_id: int) -> Group | None:
        try:
            return db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    @staticmethod
    def is_user_member(db: Session, group_id: int, user_id: int) -> bool:
        try:
            result = db.execute(
                select(Group).where(
                    (Group.id == group_id) &
                    (Group.group_members.any(User.id == user_id))
                )
            ).scalar_one_or_none()
            return result is not None
        except Exception as e:
            raise DatabaseOperationException("Failed to check group membership") from e
        
    @staticmethod
    def is_user_admin(db: Session, group_id: int, user_id: int) -> bool:
        try:
            result = db.execute(
                select(Group).where(
                    (Group.id == group_id) &
                    (Group.group_admins.any(User.id == user_id))
                )
            ).scalar_one_or_none()
            return result is not None
        except Exception as e:
            raise DatabaseOperationException("Failed to check group admin status") from e

    @staticmethod
    def create_new_group(db: Session, group_data: GroupCreate) -> Group:
        try:
            new_group = Group(
                title=group_data.title,
                password=group_data.password,
            )

            for user_id in group_data.group_members:
                user = db.execute(
                    select(User).where(User.id == user_id)
                ).scalar_one_or_none()

                if not user:
                    raise DatabaseOperationException(f"User {user_id} not found")

                new_group.group_members.append(user)

            db.add(new_group)
            db.commit()
            db.refresh(new_group)

            return new_group

        except Exception as e:
            db.rollback()
            raise DatabaseOperationException(
                "Failed to create group"
            ) from e


    @staticmethod
    def add_user_to_group(db: Session,group_id: int,user_id: int ) -> bool:
        try:
            group = db.execute(
                select(Group).where(Group.id == group_id)
            ).scalar_one_or_none()

            if not group:
                return False

            user = db.execute(
                select(User).where(User.id == user_id)
            ).scalar_one_or_none()

            if not user:
                return False

            if user not in group.group_members:
                group.group_members.append(user)

            db.commit()
            return True

        except Exception as e:
            db.rollback()
            raise DatabaseOperationException(
                "Failed to link user to group"
            ) from e


    @staticmethod
    def update_group(db: Session, group_id: int, group_data: GroupUpdate) -> Group:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise DatabaseOperationException(f"Group with id {group_id} not found")

            # nur Felder setzen, die nicht None sind
            if group_data.title is not None:
                group.title = group_data.title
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
                raise DatabaseOperationException(f"Group with id {group_id} not found")

            db.delete(group)
            db.commit()
            return True

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to delete group"
            ) from e

    @staticmethod
    def get_group_members(db: Session, group_id: int) -> list[int]:
        try:
            group = db.query(Group).filter(Group.id == group_id).first()
        except Exception as e:
            raise DatabaseOperationException("Failed to retrieve group") from e
        
        if not group:
            raise DatabaseOperationException("Group not found")
        
        return [user.id for user in group.group_members]
    

    @staticmethod
    def get_group_admins(db: Session, group_id: int) -> list[int]:
        try:
            group = db.query(Group).filter(Group.id == group_id).first()
        except Exception as e:
            raise DatabaseOperationException("Failed to retrieve group") from e
        
        if not group:
            raise DatabaseOperationException("Group not found")
        
        return [user.id for user in group.group_admins]


    @staticmethod
    def add_group_admins(db: Session, group_id: int, admin_user_ids: list[int]) -> None:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise DatabaseOperationException(f"Group with id {group_id} not found")
            
            group.group_admins.extend(db.execute(select(User).where(User.id.in_(admin_user_ids))).scalars().all())

            db.commit()
            db.refresh(group)

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to add group admins"
            ) from e
        
    @staticmethod
    def add_group_members(db: Session, group_id: int, member_user_ids: list[int]) -> None:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise DatabaseOperationException(f"Group with id {group_id} not found")
            
            group.group_members.extend(db.execute(select(User).where(User.id.in_(member_user_ids))).scalars().all())

            db.commit()
            db.refresh(group)
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to add group members"
            ) from e
        
    @staticmethod
    def remove_group_admins(db: Session, group_id: int, admin_user_ids: list[int]) -> None:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise DatabaseOperationException(f"Group with id {group_id} not found")
            
            admins_to_remove = db.execute(select(User).where(User.id.in_(admin_user_ids))).scalars().all()
            for admin in admins_to_remove:
                if admin in group.group_admins:
                    group.group_admins.remove(admin)

            db.commit()
            db.refresh(group)

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to remove group admins"
            ) from e
        
    @staticmethod
    def remove_group_members(db: Session, group_id: int, member_user_ids: list[int]) -> None:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise DatabaseOperationException(f"Group with id {group_id} not found")
            
            members_to_remove = db.execute(select(User).where(User.id.in_(member_user_ids))).scalars().all()
            for member in members_to_remove:
                if member in group.group_members:
                    group.group_members.remove(member)

            db.commit()
            db.refresh(group)

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to remove group members"
            ) from e
    # @staticmethod
    # def get_user_ids_for_group(db: Session, group_id: int) -> list[int]:
    #     try:
    #         group = db.execute(
    #             select(Group).where(Group.id == group_id)
    #         ).scalar_one_or_none()

    #         if not group:
    #             return []

    #         return [user.id for user in group.group_members]
        
    #     except Exception as e:
    #         raise DatabaseOperationException(
    #             "Failed to get user ids for group"
    #         ) from e

    @staticmethod
    def get_group_members(db: Session, group_id: int) -> list[int]:
        try:
            group = db.query(Group).filter(Group.id == group_id).first()
        except Exception as e:
            raise DatabaseOperationException("Failed to retrieve group") from e
        
        if not group:
            raise DatabaseOperationException("Group not found")
        
        return [user.id for user in group.group_members]

