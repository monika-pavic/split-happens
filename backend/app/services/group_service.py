from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from models.user_model import UserReference
from db.operations.group_operations import GroupOperations
from models.group_model import (
    GroupBase,
    GroupCreate,
    GroupMember,
    GroupMemberAdd,
    GroupMemberRemove,
    GroupResponse,
    GroupUpdate,
)
from exceptions import FailedToGetGroupsException, DatabaseOperationException, GroupNotFoundException, InvalidGroupOperationException, ForbiddenOperationException, InvalidUserException
from exceptions import EntityNotFound
from pydantic import ValidationError as PydanticValidationError
from models.custom_types.role_type import GroupRole
from core.settings import get_config
cfg = get_config()


class GroupService:
    def __init__(
        self,
        db: Session,
        groups: GroupOperations | None = None,
        users: UserOperations | None = None,
        logger: Logger | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.groups = groups or GroupOperations(db, logger=self.logger)
        self.users = users or UserOperations(db, logger=self.logger)


    def _assert_user_is_group_member(self, group_id: int, user_id: int):
        if not self.groups.is_user_member(group_id, user_id):
            raise ForbiddenOperationException("User is not a member of this group")

    def _assert_user_is_group_admin(self, group_id: int, user_id: int):
        if not self.groups.is_user_admin(group_id, user_id):
            raise ForbiddenOperationException("User is not an admin of this group")

    def add_group_members(
        self,
        group_id: int,
        members: list[GroupMemberAdd],
        current_user_id: int,
    ) -> list[GroupMember]:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)

        users = []
        # Check if emails are valid users and if not raise error else get user ids
        for m in members:
            user = self.users.get_user_by_email(str(m.user_email))
            if not user or not user.is_active:
                # Do not leak valid emails of the system, just raise generic error
                raise InvalidUserException("Failed to add members")
            users.append(user)

        # Check which users to add
        existing_memberships = self.groups.get_group_members(group_id)
        existing_user_ids = {m.user_id for m in existing_memberships}
        new_users = [user for user in users if user.id not in existing_user_ids]
        new_user_ids = [user.id for user in new_users]
        # Users are already members of the group
        if not new_user_ids:
            raise InvalidGroupOperationException("All provided users are already members of the group")

        try:
            self.groups.add_group_members(group_id, new_user_ids)
            return [
                GroupMember(
                    user=UserReference.model_validate(user, from_attributes=True),
                    group_role=GroupRole.GroupMember,
                )
                for user in new_users
            ]
        except EntityNotFound as e:
            raise GroupNotFoundException(f"Group with id {group_id} not found") from e
        except Exception as e:
            raise DatabaseOperationException("Failed to add group members") from e

    def remove_group_members(
        self,
        group_id: int,
        members: list[GroupMemberRemove],
        current_user_id: int,
    ) -> None:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)

        user_ids_to_remove = [m.user_id for m in members]
        current_memberships = self.groups.get_group_members(group_id)
        current_member_ids = [m.user_id for m in current_memberships]

        # Prevent removing last member
        if len(current_member_ids) - len(user_ids_to_remove) < 1:
            raise InvalidGroupOperationException(
                "Cannot remove last member. Delete the group instead."
            )

        # Self-removal checks
        if current_user_id in user_ids_to_remove:
            admins = self.groups.get_group_admins(group_id)

            if len(admins) == 1:
                raise InvalidGroupOperationException(
                    "You are the only admin. Assign another admin first or delete the group"
                )

        try:
            self.groups.remove_group_members(group_id, user_ids_to_remove)
        except EntityNotFound as e:
            raise GroupNotFoundException(f"Group with id {group_id} not found") from e
        except Exception as e:
            raise DatabaseOperationException("Failed to remove group members") from e


    def add_group_admins(
        self,
        group_id: int,
        admins: list[GroupMemberRemove],
        current_user_id: int,
    ) -> list[GroupMember]:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)
        admin_user_ids = [a.user_id for a in admins]

        # Verify if group exists
        group = self.groups.get_group_by_id(group_id)
        if not group:
            raise GroupNotFoundException(f"Group with id {group_id} not found")
        
        # All admins must already be members
        memberships = self.groups.get_group_members(group_id)
        member_ids = {m.user_id for m in memberships}
        for uid in admin_user_ids:
            if uid not in member_ids:
                raise InvalidGroupOperationException(
                    f"User {uid} must be a member before becoming admin"
                )
        # Check if any new admins to add
        existing_admins = self.groups.get_group_admins(group_id)
        new_admins = [uid for uid in admin_user_ids if uid not in existing_admins]

        if not new_admins:
            memberships = self.groups.get_group_members(group_id)
            current = [m for m in memberships if m.user_id in admin_user_ids]
            return [GroupMember.model_validate(m, from_attributes=True) for m in current]

        try:
            # Add new admins
            self.groups.add_group_admins(group_id, new_admins)
            # Return updated memberships for those users
            updated_memberships = self.groups.get_group_members(group_id)
            updated = [m for m in updated_memberships if m.user_id in admin_user_ids]
            return [GroupMember.model_validate(m, from_attributes=True) for m in updated]
        except Exception as e:
            raise DatabaseOperationException("Failed to add group admins") from e

    def remove_group_admins(
        self,
        group_id: int,
        admins: list[GroupMemberRemove],
        current_user_id: int,
    ) -> None:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)

        admin_user_ids = [a.user_id for a in admins]

        current_admins = self.groups.get_group_admins(group_id)

        # Prevent removing last admin
        if len(current_admins) - len(admin_user_ids) < 1:
            raise InvalidGroupOperationException(
                "Cannot remove the last admin. Assign another admin first."
            )

        # Prevent self-degrade if last admin
        if current_user_id in admin_user_ids and len(current_admins) == 1:
            raise InvalidGroupOperationException(
                "You are the only admin. Assign another admin first."
            )

        try:
            self.groups.remove_group_admins(group_id, admin_user_ids)
        except Exception as e:
            raise DatabaseOperationException("Failed to remove group admins") from e

    def get_all_groups(self) -> list[GroupBase]:
        database_groups = self.groups.get_all_groups()
        try:
            groups: list[GroupBase] = [
                GroupBase.model_validate(c, from_attributes=True)
                for c in database_groups
            ]
        except PydanticValidationError as e:
            raise FailedToGetGroupsException("Failed to convert database groups to pydantic model") from e

        return groups
    
    def get_group_by_id(self, group_id: int)-> GroupResponse | None:
        group = self.groups.get_group_by_id(group_id)
        if not group:
            raise GroupNotFoundException(f"Group with id {group_id} not found")
        return GroupResponse.model_validate(group, from_attributes=True)
    
    def create_new_group(self, group_data: GroupCreate, current_user_id: int) -> GroupResponse:
        try: 
            new_group = self.groups.create_new_group(group_data)

            # Resolve provided emails (default role: group_member)
            member_user_ids: list[int] = []
            for email in group_data.group_members:
                user = self.users.get_user_by_email(str(email))
                if not user or not user.is_active:
                    raise InvalidUserException("Failed to create group")
                if user.id not in member_user_ids:
                    member_user_ids.append(user.id)

            if member_user_ids:
                self.groups.add_group_members(new_group.id, member_user_ids)

            self.groups.upsert_group_member(
                new_group.id,
                current_user_id,
                cfg.GROUP_ADMIN_ROLE_ID,
            )

            reloaded_group = self.groups.get_group_by_id(new_group.id)
            self.logger.info("Group created id=%s", new_group.id)
            return GroupResponse.model_validate(reloaded_group, from_attributes=True)

        except PydanticValidationError as e:
            raise FailedToGetGroupsException("Failed to convert created group to response model") from e
        
        except Exception as e:
            raise DatabaseOperationException( "Failed to create group") from e

    def update_group(self, group_id: int, group_data: GroupUpdate) -> GroupResponse:
        try:
            updated_group = self.groups.update_group(group_id, group_data)
        except EntityNotFound as e:
            raise GroupNotFoundException(f"Group with id {group_id} not found") from e

        try:
            return GroupResponse.model_validate(updated_group, from_attributes=True)
        except PydanticValidationError as e:
            raise FailedToGetGroupsException("Failed to convert updated group") from e
     
    def delete_group(self, group_id: int) -> None:
        try:
            deleted = self.groups.delete_group(group_id)
        except EntityNotFound as e:
            raise GroupNotFoundException(f"Group with id {group_id} not found") from e

        if not deleted:
            raise GroupNotFoundException(f"Group with id {group_id} not found")
        
    def get_group_members(self, group_id: int, current_user_id: int) -> list[GroupMember]:
        # Caller must be member
        self._assert_user_is_group_member(group_id, current_user_id)
        try:
            memberships = self.groups.get_group_members(group_id)
            return [GroupMember.model_validate(m, from_attributes=True) for m in memberships]
        except Exception as e:
            raise DatabaseOperationException("Failed to get group members") from e