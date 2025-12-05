from sqlalchemy.orm import Session
from sqlalchemy import select

from backend.app.db.schemas.debits import Debit
from backend.app.models.debits import DebitCreate


def list_debits(db:Session):
    return db.execute(select(Debit)).scalars().all()

def get_debit_by_id(db: Session, debit_id: int):
    return db.execute(select(Debit).where(Debit.id == debit_id)).scalar_one_or_none()

def create_new_debit(db: Session, debit_data: DebitCreate):
    new_debit = Debit(
         amount = debit_data.amount,
         transaction_id=debit_data.transaction_id,
         user_id= debit_data.user_id
    )
    db.add(new_debit)
    db.commit()
    db.refresh(new_debit)
    return new_debit

def update_existing_debit(db: Session, debit_id: int, debit_data: DebitCreate):
    debit = get_debit_by_id(db, debit_id)
    if not debit:
        return None

    debit.amount = debit_data.amount
    debit.transaction_id = debit_data.transaction_id
    debit.user_id = debit_data.user_id

    db.commit()
    db.refresh(debit)
    return debit

def delete_debit(db: Session, debit_id: int):
    debit = get_debit_by_id(db, debit_id)
    if not debit:
        return False

    db.delete(debit)
    db.commit()
    return True