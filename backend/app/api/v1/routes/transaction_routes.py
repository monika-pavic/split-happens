from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import TransactionResponse, TransactionCreate, TransactionUpdate
from services import TransactionService
from exceptions import FailedToGetTransactionsException, APIServiceException, DatabaseOperationException, TransactionNotFoundException
from auth.jwt_bearer import validate_jwt_user

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.get("/" , response_model=list[TransactionResponse])
def get_all_Transactions(db: Session = Depends(get_db_session),
                         current_user_id: int = Depends(validate_jwt_user)) -> list[TransactionResponse]:
    service = TransactionService(db)
    try: 
        transactions =service.get_all_transactions()
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException:
        raise HTTPException(status_code=500,detail="Failed to retrieve transactions from database")
    
    if not transactions:
        raise HTTPException(status_code=404, detail="No transactions found")

    return transactions

@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction_by_id(transaction_id: int,db: Session = Depends(get_db_session), 
                          current_user_id: int = Depends(validate_jwt_user)):
    service = TransactionService(db)

    transaction = service.get_transaction_by_id(transaction_id)

    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return transaction

@router.post("/create",response_model=TransactionResponse)
def create_transaction(transaction_data: TransactionCreate,db: Session = Depends(get_db_session),
                       current_user_id: int = Depends(validate_jwt_user)):
    service = TransactionService(db)

    try:
        return service.create_transaction(transaction_data)

    except FailedToGetTransactionsException as e:
        raise HTTPException(status_code=500, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500,detail="Failed to create transaction")

@router.patch("/{transaction_id}", response_model=TransactionResponse)
def update_transaction(
    transaction_id: int,
    transaction_data: TransactionUpdate,
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user)
):
    transaction = TransactionService(db)
    try:
        return transaction.update_transaction(transaction_id, transaction_data)

    except TransactionNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to update transaction")

    except FailedToGetTransactionsException as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{transaction_id}", status_code=204)
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user)
):
    service = TransactionService(db)

    try:
        service.delete_transaction(transaction_id)

    except TransactionNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(
            status_code=500,
            detail="Failed to delete transaction"
        )
