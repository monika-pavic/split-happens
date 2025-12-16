from sqlalchemy.orm import Session
from db.operations import TransactionOperations
from models import TransactionBase
from exceptions import FailedToConvertTransactionsException
from pydantic import ValidationError as PydanticValidationError

class TransactionService:
    def __init__(self, db: Session):
        self.db = db
    def get_all_transactions(self) -> list[TransactionBase]:
        database_transactions = TransactionOperations.get_all_transactions(self.db)
        try:
           
            transactions: list[TransactionBase] = [TransactionBase.from_orm(c) for c in database_transactions]
        except PydanticValidationError as e:
            raise FailedToConvertTransactionsException("Failed to convert database categories to pydantic model") from e

        return transactions