from fastapi import APIRouter, Depends, HTTPException
from backend.app.db.config import get_db_session
from backend.app.models.transactions import TransactionCreate, TransactionResponse

router = APIRouter(prefix="/transactions", tags=["Transaction"])


@router.get("/", response_model=list[TransactionResponse])
async def get_transactions(db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/{transactions_id}", response_model=list[TransactionResponse])
def get_transaction(transactions_id: int, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/", response_model=TransactionCreate)
def create_transaction(transaction_data: TransactionCreate, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{transaction_id}", response_model=TransactionResponse)
def update_transaction(transaction_id: int, data: TransactionCreate, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")



@router.delete("/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")