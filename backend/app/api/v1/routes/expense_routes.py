from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.session import get_db_session
from db.schemas.expense import ExpenseCreate
from services.expense_service import create_expense_and_calculate_settlement

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post("/")
def create_expense(
    data: ExpenseCreate,
    db: Session = Depends(get_db_session),
):
    transaction, payments = create_expense_and_calculate_settlement(
        db=db,
        payer_id=data.payer_id,
        participant_ids=data.participants,
        total_amount=data.amount,
        purpose=data.purpose,
        category_id=data.category_id,
        date=data.date,
    )

    return {
        "transaction_id": transaction.id,
        "purpose": transaction.purpose,
        "amount": float(transaction.amount),
        "payments": [
            {
                "from": p["from"],
                "to": p["to"],
                "amount": p["amount_cents"] / 100,
            }
            for p in payments
        ],
    }
