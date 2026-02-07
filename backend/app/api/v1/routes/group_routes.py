from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import GroupResponse
from models.group_model import GroupCreate ,GroupUpdate, GroupMember
from services.group_service import GroupService
 
from auth.jwt_bearer import validate_jwt_user
<<<<<<< HEAD
from services.settlement_service import compute_balances
from db.operations.group_operations import GroupOperations
from db.schemas.users import User
from db.operations import TransactionOperations
from services.settlement_service import SettlementService
from auth.jwt_bearer import validate_jwt_user

router = APIRouter(prefix="/groups", tags=["groups"],dependencies=[Depends(validate_jwt_user)])




@router.get("/", response_model=list[GroupBase])
def get_all_groups(db: Session = Depends(get_db_session)):
    # Create service instance
=======
router = APIRouter(prefix="/groups", tags=["groups"])

@router.get("/", response_model=list[GroupResponse])
def get_all_groups(
    db: Session = Depends(get_db_session),
    _current_user_id: int = Depends(validate_jwt_user),
):
>>>>>>> ref/backend
    service = GroupService(db)
    groups = service.get_all_groups()

    if not groups:
        raise HTTPException(status_code=404, detail="No groups found")

    return groups

@router.get("/my")
def get_my_groups(
    user_id: int = Depends(validate_jwt_user),
    db: Session = Depends(get_db_session)
):
    group_service = GroupService(db)

    groups = group_service.get_groups_for_user(user_id)

    result = []

    for group in groups:
        transactions = TransactionOperations.get_transactions_for_group( db, group.id)

        balances = compute_balances(transactions)
        my_balance_cents = balances.get(user_id, 0)

        result.append({
            "group_id": group.id,
            "group_name": group.name,
            "balance": round(my_balance_cents / 100, 2)
        })

    return {
        "count": len(result),
        "groups": result
    }

@router.get("/settlement/me")
def get_my_global_settlement(
    user_id: int = Depends(validate_jwt_user),
    db: Session = Depends(get_db_session),
):
    groups = GroupOperations.get_groups_for_user(db, user_id)

    total_balance = 0
    details = []

    for group in groups:
        transactions = TransactionOperations.get_transactions_for_group(db, group.id)
        balances = compute_balances(transactions)

        balance = balances.get(user_id, 0) / 100
        total_balance += balance

        details.append({
            "group_id": group.id,
            "group_name": group.name,
            "balance": round(balance, 2)
        })

    return {
        "user_id": user_id,
        "total_balance": round(total_balance, 2),
        "groups": details
    }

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
<<<<<<< HEAD
    try:
        return service.update_group(group_id, group_data)

    except GroupNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to update group")

    except FailedToGetGroupsException as e:
        raise HTTPException(status_code=500, detail=str(e))
    
=======
    return service.update_group(group_id, group_data)
>>>>>>> ref/backend

@router.delete("/{group_id}", status_code=204)
def delete_group(group_id: int, 
                 db: Session = Depends(get_db_session),
                 _current_user_id: int = Depends(validate_jwt_user)):

    service = GroupService(db)
<<<<<<< HEAD

    try:
        service.delete_group(group_id)
        service.delete_group(group_id)

    except GroupNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to delete group")
=======
    service.delete_group(group_id)
>>>>>>> ref/backend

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
<<<<<<< HEAD
    try:
        return service.get_group_members(group_id, caller)
    except GroupNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except DatabaseOperationException:
        raise HTTPException(
            status_code=500,
            detail="Failed to get group members",
        )
    
@router.get("/{group_id}/settlement")
def get_group_settlement(
    group_id: int,
    db: Session = Depends(get_db_session),
):
    transactions = TransactionOperations.get_transactions_for_group(db, group_id)

    settlement_service = SettlementService()

    payments = settlement_service.calculate_settlements(transactions)
    return payments


=======
    return service.get_group_members(group_id, current_user_id)
>>>>>>> ref/backend
