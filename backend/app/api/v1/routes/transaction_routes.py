from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import TransactionBase
from services import TransactionService
from exceptions import APIServiceException, DatabaseOperationException

router = APIRouter(prefix="/transactions")

@router.get("/all", response_model=list[TransactionBase])
def get_all_Transactions(db: Session = Depends(get_db_session)) -> list[TransactionBase]:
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