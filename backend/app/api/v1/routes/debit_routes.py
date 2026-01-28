from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from services.debit_service import DebitService
from models.debit_model import DebitResponse, TotalDebtResponse
from exceptions import (
    DatabaseOperationException,
    DebitNotFoundException,
    FailedToGetDebitsException
)
from auth.jwt_bearer import validate_jwt_user

router = APIRouter(prefix="/debits", tags=["debits"])

@router.get("/{debit_id}", response_model=DebitResponse) 
def get_debit_by_id(debit_id: int, db: Session = Depends(get_db_session), current_user_id: int = Depends(validate_jwt_user)):

    service = DebitService(db)
    try:
        return service.get_debit_by_id(debit_id)
    except DebitNotFoundException:
        raise HTTPException(status_code=404, detail="Debit not found")

    except FailedToGetDebitsException as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    except DatabaseOperationException: 
        raise HTTPException(status_code= 500, detail= "Failed to retrieve debit from database")
    
@router.get("/user/{user_id}", response_model=list[DebitResponse]) #was schulde ich?
def get_debits_for_user(user_id: int, db: Session = Depends(get_db_session), current_user_id: int = Depends(validate_jwt_user)):

    service = DebitService(db)
    try:
        debits = service.get_debits_for_user(user_id)
        if not debits:
            raise HTTPException(status_code=404, detail="No debits found for this user")
        return debits
    
    except FailedToGetDebitsException as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    except DatabaseOperationException: 
        raise HTTPException(status_code= 500, detail= "Failed to retrieve user debits")
    
@router.get("/transaction/{transaction_id}", response_model=list[DebitResponse]) #wer schuldet bei dieser transaktion wie viel?
def get_debits_for_transaction(transaction_id: int, db: Session = Depends(get_db_session), current_user_id: int = Depends(validate_jwt_user)):

    service = DebitService(db)
    try:
        debits = service.get_debits_for_transaction(transaction_id)
        if not debits:
            raise HTTPException(status_code=404, detail="No debits found for this transaction")
        return debits
    
    except FailedToGetDebitsException as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    except DatabaseOperationException: 
        raise HTTPException(status_code= 500, detail= "Failed to retrieve transaction debits")
    
@router.get("/user/{user_id}/total",response_model=TotalDebtResponse)
def get_total_debt_for_user(user_id: int, db: Session = Depends(get_db_session), current_user_id: int = Depends(validate_jwt_user)):

    service = DebitService(db)

    try:
        total = service.get_total_debt_for_user(user_id)
        return {
            "user_id": user_id,
            "total_debt": total
        }

    except DebitNotFoundException:
        raise HTTPException(
            status_code=404,
            detail="No debits found for this user"
        )

    except DatabaseOperationException:
        raise HTTPException(
            status_code=500,
            detail="Failed to calculate total debt"
        )
