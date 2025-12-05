from fastapi import APIRouter, Depends, HTTPException

from backend.app.db.config import get_db_session
from backend.app.models.debits import DebitCreate, DebitResponse

router = APIRouter(prefix="/debits", tags=["debits"])

@router.get("/", response_model=list[DebitResponse])
def get_debits():
    raise HTTPException(status_code=501, detail="Not implemented")
    


@router.get("/{debit_id}", response_model=DebitResponse)
def get_debit(debit_id: int, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/", response_model=DebitResponse)
async def create_debit(debit_data: DebitCreate,  name: str, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")



@router.put("/{debit_id}", response_model=list[DebitResponse])
def update_debit(debit_id: int, debit_data: DebitCreate, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/{debit_id}")
def delete_debit(debit_id: int, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")