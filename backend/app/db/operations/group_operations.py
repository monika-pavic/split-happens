from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from sqlalchemy import delete, select, update
from sqlalchemy.orm import selectinload

from db.schemas.group_membership import GroupMembership
from db.schemas.groups import Group
from db.schemas.users import User
from models import GroupCreate, GroupUpdate
from exceptions import DatabaseOperationException, EntityNotFound
from core.settings import get_config
cfg = get_config()


class GroupOperations:
    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)

    def get_all_groups(self) -> list[Group]:
        try:
            groups = self.db.execute(select(Group)).scalars().all()
            return list(groups)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    def get_group_by_id(self, group_id: int) -> Group | None:
        try:
            return self.db.execute(
                select(Group)
                .where(Group.id == group_id)
                .options(
                    selectinload(Group.group_members).selectinload(GroupMembership.user),
                )
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    def is_user_member(self, group_id: int, user_id: int) -> bool:
        try:
            result = self.db.execute(
                select(GroupMembership).where(
                    (GroupMembership.group_id == group_id)
                    & (GroupMembership.user_id == user_id)
             )
            ).scalar_one_or_none()
            return result is not None
        except Exception as e:
            raise DatabaseOperationException("Failed to check group membership") from e
        
    def is_user_admin(self, group_id: int, user_id: int) -> bool:
        try:
            result = self.db.execute(
                select(GroupMembership).where(
                    (GroupMembership.group_id == group_id)
                    & (GroupMembership.user_id == user_id)
                    & (GroupMembership.group_role_id == cfg.GROUP_ADMIN_ROLE_ID)
                )
            ).scalar_one_or_none()
            return result is not None
        except Exception as e:
            raise DatabaseOperationException("Failed to check group admin status") from e

    def create_new_group(self, group_data: GroupCreate) -> Group:
        try:
            new_group = Group(
                title=group_data.title
            )

            self.db.add(new_group)
            self.db.commit()
            self.db.refresh(new_group)

            return new_group

        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException(
                "Failed to create group"
            ) from e


    def upsert_group_member(self, group_id: int, user_id: int, group_role_id: int) -> None:
        try:
            membership = self.db.execute(
                select(GroupMembership).where(
                    (GroupMembership.group_id == group_id)
                    & (GroupMembership.user_id == user_id)
                )
            ).scalar_one_or_none()

            if membership:
                membership.group_role_id = group_role_id
            else:
                self.db.add(
                    GroupMembership(
                        group_id=group_id,
                        user_id=user_id,
                        group_role_id=group_role_id,
                    )
                )

            self.db.commit()

        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException("Failed to upsert group member") from e


    def update_group(self, group_id: int, group_data: GroupUpdate) -> Group:
        try:
            group = self.db.execute(
                select(Group)
                .where(Group.id == group_id)
                .options(selectinload(Group.group_members).selectinload(GroupMembership.user))
            ).scalar_one_or_none()
            if not group:
                raise EntityNotFound("Group", {"id": group_id})

            # nur Felder setzen, die nicht None sind
            if group_data.title is not None:
                group.title = group_data.title
            if group_data.group_members is not None:
                # Preserve roles for users who remain in the group.
                existing_roles_by_user_id = {
                    m.user_id: m.group_role_id for m in group.group_members
                }

                new_user_ids: list[int] = []
                for email in group_data.group_members:
                    user = self.db.execute(
                        select(User).where(User.email == str(email))
                    ).scalar_one_or_none()
                    if not user:
                        raise DatabaseOperationException(
                            f"User with email {email} not found"
                        )

                    if user.id not in new_user_ids:
                        new_user_ids.append(user.id)

                # Rebuild memberships
                group.group_members = [
                    GroupMembership(
                        user_id=uid,
                        group_id=group_id,
                        group_role_id=existing_roles_by_user_id.get(uid, cfg.GROUP_MEMBER_ROLE_ID),
                    )
                    for uid in new_user_ids
                ]

            self.db.commit()
            self.db.refresh(group)
            return group

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback updating group")
            raise DatabaseOperationException(
                "Failed to update group"
            ) from e


    def delete_group(self, group_id: int) -> bool:
        try:
            group = self.db.execute(
                select(Group).where(Group.id == group_id)
            ).scalar_one_or_none()

            if not group:
                raise EntityNotFound("Group", {"id": group_id})

            self.db.delete(group)
            self.db.commit()
            return True

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback deleting group")
            raise DatabaseOperationException(
                "Failed to delete group"
            ) from e

    def get_group_members(self, group_id: int) -> list[GroupMembership]:
        try:
            memberships = self.db.execute(
                select(GroupMembership)
                .where(GroupMembership.group_id == group_id)
                .options(selectinload(GroupMembership.user))
            ).scalars().all()
        except Exception as e:
            raise DatabaseOperationException("Failed to retrieve group members") from e

        return list(memberships)

    def get_group_admins(self, group_id: int) -> list[int]:
        try:
            admin_ids = self.db.execute(
                select(GroupMembership.user_id).where(
                    (GroupMembership.group_id == group_id)
                    & (GroupMembership.group_role_id == cfg.GROUP_ADMIN_ROLE_ID)
                )
            ).scalars().all()
            return list(admin_ids)
        except Exception as e:
            raise DatabaseOperationException("Failed to retrieve group admins") from e


    def add_group_admins(self, group_id: int, admin_user_ids: list[int]) -> None:
        try:
            self.db.execute(
                update(GroupMembership)
                .where(
                    (GroupMembership.group_id == group_id)
                    & (GroupMembership.user_id.in_(admin_user_ids))
                )
                .values(group_role_id=cfg.GROUP_ADMIN_ROLE_ID)
            )
            self.db.commit()
        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback adding group admins")
            raise DatabaseOperationException("Failed to add group admins") from e
        
    def add_group_members(self, group_id: int, member_user_ids: list[int], group_role_id: int = cfg.GROUP_MEMBER_ROLE_ID) -> None:
        try:
            # Ensure group exists
            group = self.db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise EntityNotFound("Group", {"id": group_id})

            # Insert only missing memberships
            existing_ids = set(
                self.db.execute(
                    select(GroupMembership.user_id).where(GroupMembership.group_id == group_id)
                ).scalars().all()
            )

            for user_id in member_user_ids:
                if user_id in existing_ids:
                    continue
                self.db.add(
                    GroupMembership(
                        group_id=group_id,
                        user_id=user_id,
                        group_role_id=group_role_id,
                    )
                )

            self.db.commit()

        except EntityNotFound:
            raise
        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback adding group members")
            raise DatabaseOperationException(
                "Failed to add group members"
            ) from e
        
    def remove_group_admins(self, group_id: int, admin_user_ids: list[int]) -> None:
        try:
            self.db.execute(
                update(GroupMembership)
                .where(
                    (GroupMembership.group_id == group_id)
                    & (GroupMembership.user_id.in_(admin_user_ids))
                    & (GroupMembership.group_role_id == cfg.GROUP_ADMIN_ROLE_ID)
                )
                .values(group_role_id=cfg.GROUP_MEMBER_ROLE_ID)
            )
            self.db.commit()
        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback removing group admins")
            raise DatabaseOperationException("Failed to remove group admins") from e
        
    def remove_group_members(self, group_id: int, member_user_ids: list[int]) -> None:
        try:
            # Ensure group exists
            group = self.db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()
            if not group:
                raise EntityNotFound("Group", {"id": group_id})

            self.db.execute(
                delete(GroupMembership).where(
                    (GroupMembership.group_id == group_id)
                    & (GroupMembership.user_id.in_(member_user_ids))
                )
            )
            self.db.commit()

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback removing group members")
            raise DatabaseOperationException(
                "Failed to remove group members"
            ) from e