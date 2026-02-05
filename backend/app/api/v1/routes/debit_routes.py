from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from services.debit_service import DebitService
from models.debit_model import DebitResponse, TotalDebtResponse
from auth.jwt_bearer import validate_jwt_user

router = APIRouter(prefix="/debits", tags=["debits"],dependencies=[Depends(validate_jwt_user)])
    
@router.get("/user/{user_id}", response_model=list[DebitResponse]) #was schulde ich?
def get_debits_for_user(user_id: int, db: Session = Depends(get_db_session)):
    service = DebitService(db)
    debits = service.get_debits_for_user(user_id)
    if not debits:
        raise HTTPException(status_code=404, detail="No debits found for this user")
    return debits
    
@router.get("/user/{user_id}/total",response_model=TotalDebtResponse)
def get_total_debt_for_user(user_id: int, db: Session = Depends(get_db_session)):
    service = DebitService(db)
    total = service.get_total_debt_for_user(user_id)
    return {"user_id": user_id, "total_debt": total}
