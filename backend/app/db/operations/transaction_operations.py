from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.transactions import Transaction
from models.transaction_model import TransactionCreate
from exceptions import DatabaseOperationException , FailedToConvertTransactionsException

class TransactionOperations:
    @staticmethod
    def get_all_transactions(db: Session) -> list[Transaction]:
        try:
            return db.execute(select(Transaction)).scalars().all()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    @staticmethod
    def get_transaction_by_id(db: Session, transaction_id: int) -> Transaction | None:
        try:
            return db.execute(select(Transaction).where(Transaction.id == transaction_id)).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    @staticmethod
    def create_transaction(db: Session,transaction_data: TransactionCreate) -> Transaction:
        try:
            new_transaction = Transaction(
                purpose=transaction_data.purpose,
                amount=transaction_data.amount,
                date=transaction_data.date,
                group_id=transaction_data.group_id,
                user_id=transaction_data.user_id,
                category_id=transaction_data.category_id,
            )

            db.add(new_transaction)
            db.commit()
            db.refresh(new_transaction)

            return new_transaction

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to create transaction"
            ) from e


    @staticmethod
    def delete_transaction(db: Session,transaction_id: int) -> bool:
        try:
            transaction = db.execute(select(Transaction).where(Transaction.id == transaction_id)).scalar_one_or_none()
            if not transaction:
                return False

            db.delete(transaction)
            db.commit()

            return True

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to delete transaction"
            ) from e
