from sqlalchemy.orm import Session
from sqlalchemy import select

from backend.app.db.schemas.transactions import Transaction
from backend.app.models.transactions import TransactionCreate


def list_transactions(db:Session):
    return db.execute(select(Transaction)).scalars().all()

def get_transaction_by_id(db: Transaction, transaction_id: int):
    return db.execute(select(Transaction).where(Transaction.id == transaction_id)).scalar_one_or_none()

def create_new_transaction(db: Session, transaction_data: TransactionCreate):
    new_transaction = Transaction(
        amount=transaction_data.amount,
        purpose=transaction_data.purpose,
        user_id=transaction_data.user_id,
        category_id=transaction_data.category_id,
        datum=transaction_data.datum
    )
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)
    return new_transaction


def update_existing_transaction(db: Session, transaction_id: int, data: TransactionCreate):
    transaction = db.execute(
        select(Transaction).where(Transaction.id == transaction_id)
    ).scalar_one_or_none()

    if not transaction:
        return None

    transaction.amount = data.amount
    transaction.purpose = data.purpose
    transaction.datum = data.datum
    transaction.user_id = data.user_id
    transaction.category_id = data.category_id

    db.commit()
    db.refresh(transaction)
    return transaction

def delete_transaction(db: Session, transaction_id: int):
    transaction = get_transaction_by_id(db, transaction_id)
    if not transaction:
        return False

    db.delete(transaction)
    db.commit()
    return True