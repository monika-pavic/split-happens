from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from decimal import Decimal
from db.session import get_db_session
from services.debit_service import DebitService
from models.debit_model import DebitResponse
from exceptions import (
    DatabaseOperationException,
    DebitNotFoundException,
    FailedToConvertDebitsException
)

router = APIRouter(prefix="/debits", tags=["debits"])

@router.get("/{debit_id}", response_model=DebitResponse) 
def get_debit_by_id(debit_id: int, db: Session = Depends(get_db_session)):

    service = DebitService(db)
    try:
        return service.get_debit_by_id(debit_id)
    except DebitNotFoundException:
        raise HTTPException(status_code=404, detail="Debit not found")

    except FailedToConvertDebitsException as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    except DatabaseOperationException: 
        raise HTTPException(status_code= 500, detail= "Failed to retrieve debit from database")
    
@router.get("/user/{user_id}", response_model=DebitResponse) #was schulde ich?
def get_debits_for_user(user_id: int, db: Session = Depends(get_db_session)):

    service = DebitService(db)
    try:
        debits = service.get_debits_for_user(user_id)
        if not debits:
            raise HTTPException(status_code=404, detail="No debits found for this user")
        return debits
    
    except FailedToConvertDebitsException as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    except DatabaseOperationException: 
        raise HTTPException(status_code= 500, detail= "Faild to retrieve user debits")
    
@router.get("/transaction/{transaction_id}", response_model=DebitResponse) #wer schuldet bei dieser transaktion wie viel?
def get_debits_for_transaction(transaction_id: int, db: Session = Depends(get_db_session)):

    service = DebitService(db)
    try:
        debits = service.get_debits_for_transaction(transaction_id)
        if not debits:
            raise HTTPException(status_code=404, detail="No debits found for this transaction")
        return debits
    
    except FailedToConvertDebitsException as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    except DatabaseOperationException: 
        raise HTTPException(status_code= 500, detail= "Failed to retrieve transaction debits")

@router.patch("/{debit_id}", response_model=DebitResponse)
def update_debit(
    debit_id: int, amount: Decimal, db: Session = Depends(get_db_session)):

    service = DebitService(db)
    try:
        return service.update_debit(debit_id, amount)

    except DebitNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to update debit")

    except FailedToConvertDebitsException as e:
        raise HTTPException(status_code=500, detail=str(e))