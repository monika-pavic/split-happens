from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.transactions import Transaction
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