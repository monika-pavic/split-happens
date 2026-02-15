import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.custom_types.role_type import UserRole
from app.models.token_model import TokenData
from app.db.session import get_db_session
from app.models import GroupBase, GroupResponse
from app.models.group_model import (
    GroupCreate,
    GroupMember,
    GroupMemberAdd,
    GroupMemberRemove,
    GroupUpdate,
    MyGroupResponse,
)
from app.services.group_service import GroupService
from app.auth.jwt_bearer import validate_access_token, validate_access_token_roles
from app.exceptions import (
    DatabaseOperationException,
    FailedToGetGroupsException,
    ForbiddenOperationException,
    GroupNotFoundException,
    InvalidGroupOperationException,
)

router = APIRouter(
    prefix="/groups",
    tags=["groups"],
    dependencies=[Depends(validate_access_token)],
)

logger = logging.getLogger("api.v1.groups")


# ============================================================================
# GET Endpoints
# ============================================================================


@router.get("/", response_model=list[GroupBase])
def get_all_groups(db: Session = Depends(get_db_session), token_data: TokenData = Depends(validate_access_token_roles(required_role=UserRole.Admin))) -> list[GroupBase]:
    """
    Get a list of all groups. Admin-only endpoint.
    """
    service = GroupService(db, logger=logger)
    try:
        groups = service.get_all_groups()
        if not groups:
            raise HTTPException(status_code=404, detail="No groups found")
        return groups
    except FailedToGetGroupsException as e:
        logger.exception("Failed to map groups")
        raise HTTPException(status_code=500, detail="Failed to retrieve groups") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching groups")
        raise HTTPException(status_code=500, detail="Failed to retrieve groups") from e
    except Exception as e:
        logger.exception("Unhandled error fetching groups")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.get("/my", response_model=list[MyGroupResponse])
def get_my_groups(
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> list[MyGroupResponse]:
    caller_id = token_data.user_id
    service = GroupService(db)
    return service.get_my_groups(caller_id)


@router.get("/{group_id}", response_model=GroupResponse)
def get_group_by_id(
    group_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> GroupResponse:
    service = GroupService(db, logger=logger)
    caller_id = token_data.user_id
    try:
        return service.get_group_by_id(group_id, caller_id)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail="Group not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching group")
        raise HTTPException(status_code=500, detail="Failed to retrieve group") from e
    except ForbiddenOperationException as e:
        logger.warning("Forbidden operation: %s", e)
        raise HTTPException(status_code=403, detail=str(e)) from e
    except Exception as e:
        logger.exception("Unhandled error fetching group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# POST Endpoints
# ============================================================================


@router.post("/", response_model=GroupResponse, status_code=201)
def create_group(
    group_data: GroupCreate,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> GroupResponse:
    service = GroupService(db, logger=logger)
    try:
        return service.create_new_group(group_data, current_user_id=token_data.user_id)
    except FailedToGetGroupsException as e:
        logger.exception("Failed to map created group")
        raise HTTPException(status_code=500, detail="Failed to create group") from e
    except DatabaseOperationException as e:
        logger.exception("Database error creating group")
        raise HTTPException(status_code=500, detail="Failed to create group") from e
    except Exception as e:
        logger.exception("Unhandled error creating group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# PATCH Endpoints
# ============================================================================


@router.patch("/{group_id}", response_model=GroupResponse)
def update_group(
    group_id: int,
    group_data: GroupUpdate,
    token_data: TokenData = Depends(validate_access_token),
    db: Session = Depends(get_db_session),
) -> GroupResponse:
    service = GroupService(db, logger=logger)
    try:
        return service.update_group(group_id, group_data, caller_id=token_data.user_id)

    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error updating group")
        raise HTTPException(status_code=500, detail="Failed to update group") from e
    except FailedToGetGroupsException as e:
        logger.exception("Failed to map updated group")
        raise HTTPException(status_code=500, detail=str(e)) from e
    except Exception as e:
        logger.exception("Unhandled error updating group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# DELETE Endpoints
# ============================================================================


@router.delete("/{group_id}", status_code=204)
def delete_group(
    group_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> None:
    service = GroupService(db, logger=logger)

    try:
        service.delete_group(group_id, caller_id=token_data.user_id)

    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error deleting group")
        raise HTTPException(status_code=500, detail="Failed to delete group") from e
    except Exception as e:
        logger.exception("Unhandled error deleting group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# POST Special Operations (Members, Admins)
# ============================================================================


@router.post("/{group_id}/members", status_code=201, response_model=list[GroupMember])
def add_group_members(
    group_id: int,
    members: list[GroupMemberAdd],
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> list[GroupMember]:
    """
    Add users to a group by email address.

    Payload Format:
    [
      {"user_email": "alice@example.com"},
      {"user_email": "bob@example.com"}
    ]

    Returns 201 with GroupResponse if successful.

    Error Handling:
    - 403 Forbidden: current_user is not admin
    - 400 Bad Request: invalid group operation (e.g., user already member)
    - 404 Not Found: group_id doesn't exist
    - 500 Internal Server Error: DB/unhandled errors
    """
    service = GroupService(db, logger=logger)
    caller_id = token_data.user_id
    try:
        return service.add_group_members(group_id, members, caller_id)
    except ForbiddenOperationException as e:
        logger.warning("Forbidden operation: %s", e)
        raise HTTPException(status_code=403, detail=str(e)) from e
    except InvalidGroupOperationException as e:
        logger.warning("Invalid group operation: %s", e)
        raise HTTPException(status_code=400, detail=str(e)) from e
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error adding group members")
        raise HTTPException(
            status_code=500,
            detail="Failed to add group members",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error adding group members")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.post(
    "/{group_id}/admins",
    response_model=list[GroupMember],
    status_code=201,
)
def add_group_admins(
    group_id: int,
    admins: list[GroupMemberRemove],
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> list[GroupMember]:
    service = GroupService(db, logger=logger)
    caller_id = token_data.user_id
    try:
        return service.add_group_admins(group_id, admins, current_user_id=caller_id)
    except ForbiddenOperationException as e:
        logger.warning("Forbidden operation: %s", e)
        raise HTTPException(status_code=403, detail=str(e)) from e
    except InvalidGroupOperationException as e:
        logger.warning("Invalid group operation: %s", e)
        raise HTTPException(status_code=400, detail=str(e)) from e
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error adding group admins")
        raise HTTPException(
            status_code=500,
            detail="Failed to add group admins",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error adding group admins")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# GET Special Operations (Members)
# ============================================================================


@router.get("/{group_id}/members", response_model=list[GroupMember])
def get_group_members(
    group_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> list[GroupMember]:
    service = GroupService(db, logger=logger)
    caller_id = token_data.user_id
    try:
        return service.get_group_members(group_id, current_user_id=caller_id)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching group members")
        raise HTTPException(
            status_code=500,
            detail="Failed to get group members",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error fetching group members")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# DELETE Special Operations (Members, Admins)
# ============================================================================


@router.delete("/{group_id}/members", status_code=204)
def remove_group_members(
    group_id: int,
    members: list[GroupMemberRemove],
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> None:
    service = GroupService(db, logger=logger)
    caller_id = token_data.user_id
    try:
        service.remove_group_members(group_id, members, current_user_id=caller_id)
    except ForbiddenOperationException as e:
        logger.warning("Forbidden operation: %s", e)
        raise HTTPException(status_code=403, detail=str(e)) from e
    except InvalidGroupOperationException as e:
        logger.warning("Invalid group operation: %s", e)
        raise HTTPException(status_code=400, detail=str(e)) from e
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error removing group members")
        raise HTTPException(
            status_code=500,
            detail="Failed to remove group members",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error removing group members")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.delete(
    "/{group_id}/admins",
    status_code=204,
)
def remove_group_admins(
    group_id: int,
    admins: list[GroupMemberRemove],
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> None:
    service = GroupService(db, logger=logger)
    caller_id = token_data.user_id
    try:
        service.remove_group_admins(group_id, admins, current_user_id=caller_id)
    except ForbiddenOperationException as e:
        logger.warning("Forbidden operation: %s", e)
        raise HTTPException(status_code=403, detail=str(e)) from e
    except InvalidGroupOperationException as e:
        logger.warning("Invalid group operation: %s", e)
        raise HTTPException(status_code=400, detail=str(e)) from e
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error removing group admins")
        raise HTTPException(
            status_code=500,
            detail="Failed to remove group admins",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error removing group admins")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e