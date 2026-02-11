from sqlalchemy.orm import Session
from db.operations import GroupOperations
from models.group_model import GroupBase, GroupResponse, GroupCreate, GroupUpdate, GroupMember, GroupAdmin
from exceptions import FailedToGetGroupsException, DatabaseOperationException, GroupNotFoundException, InvalidGroupOperationException, ForbiddenOperationException
from pydantic import ValidationError as PydanticValidationError
from models.group_model import MyGroupResponse

class GroupService:
    def __init__(self, db: Session):
        self.db = db

    def _assert_user_is_group_member(self, group_id: int, user_id: int):
        if not GroupOperations.is_user_member(self.db, group_id, user_id):
            raise ForbiddenOperationException("User is not a member of this group")

    def _assert_user_is_group_admin(self, group_id: int, user_id: int):
        if not GroupOperations.is_user_admin(self.db, group_id, user_id):
            raise ForbiddenOperationException("User is not an admin of this group")

    def add_group_members(
        self,
        group_id: int,
        members: list[GroupMember],
        current_user_id: int,
    ) -> list[GroupMember]:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)

        user_ids = [m.user_id for m in members]

        # Check which users to add
        existing_members = GroupOperations.get_group_members(self.db, group_id)
        new_user_ids = [uid for uid in user_ids if uid not in existing_members]
        # Users are already members of the group
        if not new_user_ids:
            return members

        try:
            GroupOperations.add_group_members(self.db, group_id, new_user_ids)
            return members
        except Exception as e:
            raise DatabaseOperationException("Failed to add group members") from e

    def get_my_groups(self, user_id: int):
        try:
            rows = GroupOperations.get_groups_for_user_with_member_count(self.db, user_id)
        except Exception as e:
            raise DatabaseOperationException("Failed to get my groups") from e

        return [
            {
                "id": r.id,
                "title": r.title,
                "member_count": r.member_count,
                "userbalance": 0.0
            }
            for r in rows
        ]





    def remove_group_members(
        self,
        group_id: int,
        members: list[GroupMember],
        current_user_id: int,
    ) -> None:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)

        user_ids_to_remove = [m.user_id for m in members]

        current_members = GroupOperations.get_group_members(self.db, group_id)

        # Prevent removing last member
        if len(current_members) - len(user_ids_to_remove) < 1:
            raise InvalidGroupOperationException(
                "Cannot remove last member. Delete the group instead."
            )

        # Self-removal checks
        if current_user_id in user_ids_to_remove:
            admins = GroupOperations.get_group_admins(self.db, group_id)

            if len(admins) == 1:
                raise InvalidGroupOperationException(
                    "You are the only admin. Assign another admin first or delete the group"
                )

        try:
            GroupOperations.remove_group_members(self.db, group_id, user_ids_to_remove)
        except Exception as e:
            raise DatabaseOperationException("Failed to remove group members") from e


    def add_group_admins(
        self,
        group_id: int,
        admins: list[GroupAdmin],
        current_user_id: int,
    ) -> list[GroupAdmin]:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)
        admin_user_ids = [a.user_id for a in admins]

        # Verify if group exists
        group = GroupOperations.get_group_by_id(self.db, group_id)
        if not group:
            raise GroupNotFoundException(f"Group with id {group_id} not found")
        
        # All admins must already be members
        members = GroupOperations.get_group_members(self.db, group_id)
        for uid in admin_user_ids:
            if uid not in members:
                raise InvalidGroupOperationException(
                    f"User {uid} must be a member before becoming admin"
                )
        # Check if any new admins to add
        existing_admins = GroupOperations.get_group_admins(self.db, group_id)
        new_admins = [uid for uid in admin_user_ids if uid not in existing_admins]

        if not new_admins:
            return admins

        try:
            # Add new admins
            GroupOperations.add_group_admins(self.db, group_id, new_admins)
            return admins
        except Exception as e:
            raise DatabaseOperationException("Failed to add group admins") from e

    def remove_group_admins(
        self,
        group_id: int,
        admins: list[GroupAdmin],
        current_user_id: int,
    ) -> None:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)

        admin_user_ids = [a.user_id for a in admins]

        current_admins = GroupOperations.get_group_admins(self.db, group_id)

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
            GroupOperations.remove_group_admins(self.db, group_id, admin_user_ids)
        except Exception as e:
            raise DatabaseOperationException("Failed to remove group admins") from e

    def get_all_groups(self) -> list[GroupBase]:
        database_groups = GroupOperations.get_all_groups(self.db)
        try:
           
            groups: list[GroupBase] = [GroupBase.from_orm(c) for c in database_groups]
        except PydanticValidationError as e:
            raise FailedToGetGroupsException("Failed to convert database groups to pydantic model") from e

        return groups
    
    def get_group_by_id(self, group_id: int)-> GroupResponse | None:
        group = GroupOperations.get_group_by_id(self.db, group_id)
        if not group:
            return None

        return GroupResponse.model_validate(group)
    
    def create_new_group(self, group_data: GroupCreate) -> GroupResponse:
        try: 
            new_group = GroupOperations.create_new_group(self.db, group_data)
            return GroupResponse.model_validate(new_group)

        except PydanticValidationError as e:
            raise FailedToGetGroupsException("Failed to convert created group to response model") from e
        
        except Exception as e:
            raise DatabaseOperationException( "Failed to create group") from e

    def update_group(self, group_id: int, group_data: GroupUpdate) -> GroupResponse:
        updated_group = GroupOperations.update_group(self.db, group_id, group_data)
        if not updated_group:
            raise GroupNotFoundException(f"Group with id {group_id} not found")

        try:
            return GroupResponse.model_validate(updated_group)
        except PydanticValidationError as e:
            raise FailedToGetGroupsException("Failed to convert updated group") from e
     
    def delete_group(self, group_id: int) -> None:
        deleted = GroupOperations.delete_group(self.db, group_id)

        if not deleted:
            raise GroupNotFoundException(f"Group with id {group_id} not found")
        
    def get_group_members(self, group_id: int, current_user_id: int) -> list[GroupMember]:
        # Caller must be member
        if not self._assert_user_is_group_member(group_id, current_user_id):
            raise InvalidGroupOperationException("Caller is not a member of the group")
        try:
            user_ids = GroupOperations.get_group_members(self.db, group_id)
            return [GroupMember(user_id=uid) for uid in user_ids]
        except Exception as e:
            raise DatabaseOperationException("Failed to get group members") from e