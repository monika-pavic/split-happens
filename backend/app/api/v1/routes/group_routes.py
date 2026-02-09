import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import GroupBase, GroupResponse
from models.group_model import GroupCreate, GroupMember, GroupMemberAdd, GroupMemberRemove, GroupUpdate
from services.group_service import GroupService
from exceptions import DatabaseOperationException, FailedToGetGroupsException, GroupNotFoundException
from auth.jwt_bearer import validate_jwt_user
router = APIRouter(prefix="/groups", tags=["groups"],dependencies=[Depends(validate_jwt_user)])

logger = logging.getLogger("api.v1.groups")

@router.get("/", response_model=list[GroupBase])
def get_all_groups(db: Session = Depends(get_db_session)):
    # Create service instance
    service = GroupService(db, logger=logger)
    try:
        # Call service method to get all groups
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

@router.get("/{group_id}", response_model=GroupResponse)
def get_group_by_id(group_id: int,
                    db: Session = Depends(get_db_session)):
    service = GroupService(db, logger=logger)
    try:
        return service.get_group_by_id(group_id)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail="Group not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching group")
        raise HTTPException(status_code=500, detail="Failed to retrieve group") from e
    except Exception as e:
        logger.exception("Unhandled error fetching group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

@router.post("/", response_model=GroupResponse)
def create_group(group_data: GroupCreate, 
                 db: Session = Depends(get_db_session), 
                 current_user_id: int = Depends(validate_jwt_user)):
    service = GroupService(db, logger=logger)
    try:
        return service.create_new_group(group_data, current_user_id=current_user_id)
    
    except FailedToGetGroupsException as e:
        logger.exception("Failed to map created group")
        raise HTTPException(status_code=500, detail="Failed to create group") from e
    except DatabaseOperationException as e:
        logger.exception("Database error creating group")
        raise HTTPException(status_code=500, detail="Failed to create group") from e
    except Exception as e:
        logger.exception("Unhandled error creating group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

@router.patch("/{group_id}", response_model=GroupResponse)
def update_group(group_id: int, 
                 group_data: GroupUpdate, 
                 db: Session = Depends(get_db_session)):
    service = GroupService(db, logger=logger)
    try:
        return service.update_group(group_id, group_data)

    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException as e:
        logger.exception("Database error updating group")
        raise HTTPException(status_code=500, detail="Failed to update group") from e

    except FailedToGetGroupsException as e:
        logger.exception("Failed to map updated group")
        raise HTTPException(status_code=500, detail=str(e))

    except Exception as e:
        logger.exception("Unhandled error updating group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

@router.delete("/{group_id}", status_code=204)
def delete_group(group_id: int, 
                 db: Session = Depends(get_db_session)):
    service = GroupService(db, logger=logger)

    try:
        service.delete_group(group_id)

    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException as e:
        logger.exception("Database error deleting group")
        raise HTTPException(status_code=500, detail="Failed to delete group") from e
    except Exception as e:
        logger.exception("Unhandled error deleting group")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

@router.post("/{group_id}/members",status_code=201)
def add_group_members(
    group_id: int,
    members: list[GroupMemberAdd],
    db: Session = Depends(get_db_session)
):
    service = GroupService(db, logger=logger)
    caller = 1
    try:
        return service.add_group_members(group_id, members, caller)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e))
    except DatabaseOperationException as e:
        logger.exception("Database error adding group members")
        raise HTTPException(
            status_code=500,
            detail="Failed to add group members",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error adding group members")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.delete("/{group_id}/members",status_code=204)
def remove_group_members(
    group_id: int,
    members: list[GroupMemberRemove],
    db: Session = Depends(get_db_session)
):
    service = GroupService(db, logger=logger)
    caller = 1
    try:
        service.remove_group_members(group_id, members, caller)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e))
    except DatabaseOperationException as e:
        logger.exception("Database error removing group members")
        raise HTTPException(
            status_code=500,
            detail="Failed to remove group members",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error removing group members")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.post(
    "/{group_id}/admins",
    response_model=list[GroupMember],
    status_code=201,
)
def add_group_admins(
    group_id: int,
    admins: list[GroupMemberRemove],
    db: Session = Depends(get_db_session)
):
    service = GroupService(db, logger=logger)
    caller = 1

    try:
        return service.add_group_admins(group_id, admins, caller)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e))
    except DatabaseOperationException as e:
        logger.exception("Database error adding group admins")
        raise HTTPException(
            status_code=500,
            detail="Failed to add group admins",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error adding group admins")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.delete(
    "/{group_id}/admins",
    status_code=204,
)
def remove_group_admins(
    group_id: int,
    admins: list[GroupMemberRemove],
    db: Session = Depends(get_db_session)
):
    service = GroupService(db, logger=logger)
    caller = 1
    try:
        service.remove_group_admins(group_id, admins, caller)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e))
    except DatabaseOperationException as e:
        logger.exception("Database error removing group admins")
        raise HTTPException(
            status_code=500,
            detail="Failed to remove group admins",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error removing group admins")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e
    
@router.get("/{group_id}/members", response_model=list[GroupMember])
def get_group_members( 
    group_id: int,
    db: Session = Depends(get_db_session),
    caller: int = 1
):
    service = GroupService(db, logger=logger)
    try:
        return service.get_group_members(group_id, caller)
    except GroupNotFoundException as e:
        logger.warning("Group not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e))
    except DatabaseOperationException as e:
        logger.exception("Database error fetching group members")
        raise HTTPException(
            status_code=500,
            detail="Failed to get group members",
        ) from e
    except Exception as e:
        logger.exception("Unhandled error fetching group members")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e