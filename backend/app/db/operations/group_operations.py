from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.groups import Group
from db.schemas.association_tables import group_members
from db.schemas.users import User
from models import InternalGroup, InternalGroupCreate, InternalGroupUpdate
from models.group_model import InternalGroupMember
from models.user_model import InternalUserRef
from models.custom_types import GroupRole
from exceptions import DatabaseOperationException
from models import GroupMember


class GroupOperations:

    @staticmethod
    def _to_internal_group(group: Group) -> InternalGroup:
        admin_ids = {u.id for u in group.group_admins}
        return InternalGroup(
            id=group.id,
            title=group.title,
            password=group.password,
            members=[
                InternalGroupMember(
                    user=InternalUserRef(
                        id=u.id,
                        username=u.username,
                        email=u.email,
                        firstname=u.first_name,
                        lastname=u.last_name,
                    ),
                    group_role=(GroupRole.GROUP_ADMIN if u.id in admin_ids else GroupRole.GROUP_MEMBER),
                )
                for u in group.group_members
            ],
        )

    @staticmethod
    def get_all_groups(db: Session) -> list[InternalGroup]:
        try:
            groups = db.execute(select(Group)).scalars().all()
            return [GroupOperations._to_internal_group(g) for g in list(groups)]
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
    def get_group_by_id(db: Session, group_id: int) -> InternalGroup | None:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if group is None:
                return None
            return GroupOperations._to_internal_group(group)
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
    def create_new_group(db: Session, group_data: InternalGroupCreate) -> InternalGroup:
        try:
            new_group = Group(
                title=group_data.title,
                password=group_data.password,
            )

            for member in group_data.members:
                user = db.execute(select(User).where(User.id == member.user.id)).scalar_one_or_none()

                if not user:
                    raise DatabaseOperationException(f"User {member.user.id} not found")

                new_group.group_members.append(user)

                if member.group_role == GroupRole.GROUP_ADMIN and user not in new_group.group_admins:
                    new_group.group_admins.append(user)

            db.add(new_group)
            db.commit()
            db.refresh(new_group)

            return GroupOperations._to_internal_group(new_group)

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
    def update_group(db: Session, group_id: int, group_data: InternalGroupUpdate) -> InternalGroup:
        try:
            group = db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise DatabaseOperationException(f"Group with id {group_id} not found")

            # nur Felder setzen, die nicht None sind
            if group_data.title is not None:
                group.title = group_data.title
            if group_data.password is not None:
                group.password = group_data.password
            if group_data.members is not None:
                member_ids = [m.user.id for m in group_data.members]
                users = db.execute(select(User).where(User.id.in_(member_ids))).scalars().all()
                group.group_members = list(users)

                requested_admin_ids = {m.user.id for m in group_data.members if m.group_role == GroupRole.GROUP_ADMIN}
                existing_admin_ids = {u.id for u in group.group_admins}
                next_admin_ids = (existing_admin_ids | requested_admin_ids) & set(member_ids)
                admins = db.execute(select(User).where(User.id.in_(list(next_admin_ids)))).scalars().all()
                group.group_admins = list(admins)

            db.commit()
            db.refresh(group)
            return GroupOperations._to_internal_group(group)

        except Exception as e:
            db.rollback()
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
            db.rollback()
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

