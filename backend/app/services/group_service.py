from sqlalchemy.orm import Session
from db.operations import GroupOperations
from models.group_model import GroupResponse, GroupCreate, GroupUpdate, GroupMember
from models import InternalGroup, InternalGroupCreate, InternalGroupUpdate
from models.group_model import InternalGroupMember
from models.user_model import InternalUserRef
from models.custom_types import GroupRole
from exceptions import FailedToGetGroupsException, DatabaseOperationException, GroupNotFoundException, InvalidGroupOperationException, ForbiddenOperationException

class GroupService:
    def __init__(self, db: Session, group_operations=GroupOperations):
        self.db = db
        self.group_operations = group_operations

    def _to_internal_create(self, dto: GroupCreate) -> InternalGroupCreate:
        return InternalGroupCreate(
            title=dto.title,
            password=dto.password,
            members=[
                InternalGroupMember(user=InternalUserRef(id=uid), group_role=GroupRole.GROUP_MEMBER)
                for uid in list(dto.group_members)
            ],
        )

    def _to_internal_update(self, dto: GroupUpdate) -> InternalGroupUpdate:
        members: list[InternalGroupMember] | None = None
        if dto.group_members is not None:
            member_ids = [int(x) for x in dto.group_members]
            members = [
                InternalGroupMember(user=InternalUserRef(id=uid), group_role=GroupRole.GROUP_MEMBER)
                for uid in member_ids
            ]

        return InternalGroupUpdate(
            title=dto.title,
            password=dto.password,
            members=members,
        )

    def _internal_to_response(self, internal: InternalGroup) -> GroupResponse:
        return GroupResponse(
            id=internal.id,
            title=internal.title,
            password=internal.password,
            group_members=[m.user.id for m in internal.members],
            userbalance=0.0,
        )


    def _assert_user_is_group_member(self, group_id: int, user_id: int):
        if not self.group_operations.is_user_member(self.db, group_id, user_id):
            raise ForbiddenOperationException("User is not a member of this group")

    def _assert_user_is_group_admin(self, group_id: int, user_id: int):
        if not self.group_operations.is_user_admin(self.db, group_id, user_id):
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
            self.group_operations.add_group_members(self.db, group_id, new_user_ids)
            return members
        except Exception as e:
            raise DatabaseOperationException("Failed to add group members") from e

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
            self.group_operations.remove_group_members(self.db, group_id, user_ids_to_remove)
        except Exception as e:
            raise DatabaseOperationException("Failed to remove group members") from e


    def add_group_admins(
        self,
        group_id: int,
        admins: list[GroupMember],
        current_user_id: int,
    ) -> list[GroupMember]:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)
        admin_user_ids = [a.user_id for a in admins]

        # Verify if group exists
        group = self.group_operations.get_group_by_id(self.db, group_id)
        if not group:
            raise GroupNotFoundException(f"Group with id {group_id} not found")
        
        # All admins must already be members
        members = self.group_operations.get_group_members(self.db, group_id)
        for uid in admin_user_ids:
            if uid not in members:
                raise InvalidGroupOperationException(
                    f"User {uid} must be a member before becoming admin"
                )
        # Check if any new admins to add
        existing_admins = self.group_operations.get_group_admins(self.db, group_id)
        new_admins = [uid for uid in admin_user_ids if uid not in existing_admins]

        if not new_admins:
            return [GroupMember(user_id=uid, group_role=GroupRole.GROUP_ADMIN) for uid in admin_user_ids]

        try:
            # Add new admins
            self.group_operations.add_group_admins(self.db, group_id, new_admins)
            return [GroupMember(user_id=uid, group_role=GroupRole.GROUP_ADMIN) for uid in admin_user_ids]
        except Exception as e:
            raise DatabaseOperationException("Failed to add group admins") from e

    def remove_group_admins(
        self,
        group_id: int,
        admins: list[GroupMember],
        current_user_id: int,
    ) -> None:
        # Caller must be admin
        self._assert_user_is_group_admin(group_id, current_user_id)

        admin_user_ids = [a.user_id for a in admins]

        current_admins = self.group_operations.get_group_admins(self.db, group_id)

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
            self.group_operations.remove_group_admins(self.db, group_id, admin_user_ids)
        except Exception as e:
            raise DatabaseOperationException("Failed to remove group admins") from e

    def get_all_groups(self) -> list[GroupResponse]:
        try:
            groups: list[InternalGroup] = self.group_operations.get_all_groups(self.db)
            return [self._internal_to_response(g) for g in groups]
        except Exception as e:
            raise FailedToGetGroupsException("Failed to retrieve groups") from e
    
    def get_groups_for_user(self, user_id: int):
        return GroupOperations.get_groups_for_user(self.db, user_id)
    
    def get_group_by_id(self, group_id: int)-> GroupResponse | None:
        grp = self.group_operations.get_group_by_id(self.db, group_id)
        return self._internal_to_response(grp) if grp else None
    
    def create_new_group(self, group_data: GroupCreate) -> GroupResponse:
        try: 
            internal_create = self._to_internal_create(group_data)
            created: InternalGroup = self.group_operations.create_new_group(
                self.db, internal_create
            )
            return self._internal_to_response(created)
        
        except Exception as e:
            raise DatabaseOperationException( "Failed to create group") from e

    def update_group(self, group_id: int, group_data: GroupUpdate) -> GroupResponse:
        internal_update = self._to_internal_update(group_data)
        updated_group = self.group_operations.update_group(
            self.db, group_id, internal_update
        )
        if not updated_group:
            raise GroupNotFoundException(f"Group with id {group_id} not found")

        return self._internal_to_response(updated_group)
     
    def delete_group(self, group_id: int) -> None:
        deleted = self.group_operations.delete_group(self.db, group_id)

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