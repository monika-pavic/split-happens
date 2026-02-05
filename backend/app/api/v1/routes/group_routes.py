from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import GroupResponse
from models.group_model import GroupCreate ,GroupUpdate, GroupMember
from services.group_service import GroupService
 
from auth.jwt_bearer import validate_jwt_user
router = APIRouter(prefix="/groups", tags=["groups"])

@router.get("/", response_model=list[GroupResponse])
def get_all_groups(
    db: Session = Depends(get_db_session),
    _current_user_id: int = Depends(validate_jwt_user),
):
    service = GroupService(db)
    groups = service.get_all_groups()

    if not groups:
        raise HTTPException(status_code=404, detail="No groups found")

    return groups

@router.get("/{group_id}", response_model=GroupResponse)
def get_group_by_id(group_id: int,
                    db: Session = Depends(get_db_session),
                    _current_user_id: int = Depends(validate_jwt_user)):
    service = GroupService(db)

    group = service.get_group_by_id(group_id)

    if not group:
        raise HTTPException(status_code=404, detail="Group not found")

    return group

@router.post("/", response_model=GroupResponse)
def create_group(group_data: GroupCreate, 
                 db: Session = Depends(get_db_session), 
                 current_user_id: int = Depends(validate_jwt_user)):

    service = GroupService(db)
    return service.create_new_group(group_data)

@router.patch("/{group_id}", response_model=GroupResponse)
def update_group(group_id: int, 
                 group_data: GroupUpdate, 
                 db: Session = Depends(get_db_session),
                 _current_user_id: int = Depends(validate_jwt_user)):

    service = GroupService(db)
    return service.update_group(group_id, group_data)

@router.delete("/{group_id}", status_code=204)
def delete_group(group_id: int, 
                 db: Session = Depends(get_db_session),
                 _current_user_id: int = Depends(validate_jwt_user)):

    service = GroupService(db)
    service.delete_group(group_id)

@router.post("/{group_id}/members",status_code=201)
def add_group_members(
    group_id: int,
    members: list[GroupMember],
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user),
):
    service = GroupService(db)
    return service.add_group_members(group_id, members, current_user_id)


@router.delete("/{group_id}/members",status_code=204)
def remove_group_members(
    group_id: int,
    members: list[GroupMember],
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user),
):
    service = GroupService(db)
    service.remove_group_members(group_id, members, current_user_id)


@router.post(
    "/{group_id}/admins",
    response_model=list[GroupMember],
    status_code=201,
)
def add_group_admins(
    group_id: int,
    admins: list[GroupMember],
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user),
):
    service = GroupService(db)
    return service.add_group_admins(group_id, admins, current_user_id)


@router.delete(
    "/{group_id}/admins",
    status_code=204,
)
def remove_group_admins(
    group_id: int,
    admins: list[GroupMember],
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user),
):
    service = GroupService(db)
    service.remove_group_admins(group_id, admins, current_user_id)
    
@router.get("/{group_id}/members", response_model=list[GroupMember])
def get_group_members( 
    group_id: int,
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user),
):
    service = GroupService(db)
    return service.get_group_members(group_id, current_user_id)