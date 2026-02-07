from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import TransactionResponse, TransactionCreate, TransactionUpdate
<<<<<<< HEAD
from services import TransactionService, DebitService
from exceptions import FailedToGetTransactionsException, APIServiceException, DatabaseOperationException, TransactionNotFoundException
=======
from services import TransactionService
>>>>>>> ref/backend
from auth.jwt_bearer import validate_jwt_user

from models.transaction_model import Transaction_Calculation
from services.settlement_service import SettlementService
router = APIRouter(prefix="/transactions", tags=["transactions"], dependencies=[Depends(validate_jwt_user)])





@router.get("/" , response_model=list[TransactionResponse])
def get_all_Transactions(db: Session = Depends(get_db_session)) -> list[TransactionResponse]:
<<<<<<< HEAD
    debit_service = DebitService(db)
    service = TransactionService(db, debit_service)
    try: 
        transactions =service.get_all_transactions()
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException:
        raise HTTPException(status_code=500,detail="Failed to retrieve transactions from database")
=======
    service = TransactionService(db)
    transactions = service.get_all_transactions()
>>>>>>> ref/backend
    
    if not transactions:
        raise HTTPException(status_code=404, detail="No transactions found")

    return transactions

@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction_by_id(transaction_id: int,db: Session = Depends(get_db_session)):
    debit_service = DebitService(db)
    service = TransactionService(db, debit_service)

    transaction = service.get_transaction_by_id(transaction_id)


    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return transaction

@router.post("/create",response_model=TransactionResponse)
def create_transaction(transaction_data: TransactionCreate,db: Session = Depends(get_db_session)):
<<<<<<< HEAD
    debit_service = DebitService(db)
    service = TransactionService(db, debit_service)


    try:
         return service.create_transaction(transaction_data)

    except FailedToGetTransactionsException as e:
        raise HTTPException(status_code=500, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500,detail="Failed to create transaction")
=======
    service = TransactionService(db)
    return service.create_transaction(transaction_data)
>>>>>>> ref/backend


@router.patch("/{transaction_id}", response_model=TransactionResponse)
def update_transaction(
    transaction_id: int,
    transaction_data: TransactionUpdate,
    db: Session = Depends(get_db_session)
):
<<<<<<< HEAD
    debit_service = DebitService(db)
    service = TransactionService(db, debit_service)
    try:
        return service.update_transaction(transaction_id, transaction_data)

    except TransactionNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to update transaction")

    except FailedToGetTransactionsException as e:
        raise HTTPException(status_code=500, detail=str(e))
=======
    transaction = TransactionService(db)
    return transaction.update_transaction(transaction_id, transaction_data)
>>>>>>> ref/backend


@router.delete("/{transaction_id}", status_code=204)
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db_session)
):
<<<<<<< HEAD
    debit_service = DebitService(db)
    service = TransactionService(db, debit_service)

    try:
        service.delete_transaction(transaction_id)

    except TransactionNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(
            status_code=500,
            detail="Failed to delete transaction"
        )


=======
    service = TransactionService(db)
    service.delete_transaction(transaction_id)
>>>>>>> ref/backend
