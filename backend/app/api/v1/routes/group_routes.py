from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import GroupBase, GroupResponse
from models.group_model import GroupCreate ,GroupUpdate
from services import GroupService
from exceptions import APIServiceException, DatabaseOperationException, FailedToGetGroupsException, GroupNotFoundException
from services.settlement_service import invert_settlements

router = APIRouter(prefix="/groups", tags=["groups"])

from db.operations import TransactionOperations
from services.settlement_service import SettlementService

@router.get("/", response_model=list[GroupBase])
def get_all_groups(db: Session = Depends(get_db_session)) -> list[GroupBase]:
    # Create service instance
    service = GroupService(db)
    try:
        # Call service method to get all groups
        groups = service.get_all_groups()
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail="Failed to retrieve groups from database") from e

    if not groups:
        raise HTTPException(status_code=404, detail="No groups found")

    return groups

@router.get("/{group_id}", response_model=GroupResponse)
def get_group_by_id(group_id: int,db: Session = Depends(get_db_session)):
    service = GroupService(db)

    group = service.get_group_by_id(group_id)

    if not group:
        raise HTTPException(status_code=404, detail="Group not found")

    return group

@router.post("/", response_model=GroupResponse)
def create_group(group_data: GroupCreate, db: Session = Depends(get_db_session)):
    service = GroupService(db)
    try:
        return service.create_new_group(group_data)
    
    except FailedToGetGroupsException:
        raise HTTPException(status_code=500, detail ="Failed to create group")
    
@router.patch("/{group_id}", response_model=GroupResponse)
def update_group(
    group_id: int,
    group_data: GroupUpdate,
    db: Session = Depends(get_db_session)
):
    service = GroupService(db)
    try:
        return service.update_group(group_id, group_data)

    except GroupNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to update group")

    except FailedToGetGroupsException as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{group_id}", status_code=204)
def delete_group(group_id: int, db: Session = Depends(get_db_session)):
    service = GroupService(db)

    try:
        service.delete_group(group_id)

    except GroupNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to delete group")
    
@router.get("/{group_id}/settlement")
def get_group_settlement(
    group_id: int,
    db: Session = Depends(get_db_session),
):
    transactions = TransactionOperations.get_transactions_for_group(db, group_id)

    settlement_service = SettlementService()

    payments = settlement_service.calculate_settlements(transactions)
    return payments
