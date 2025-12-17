from sqlalchemy.orm import Session
from db.operations import TransactionOperations
from models import TransactionResponse
from exceptions import FailedToConvertTransactionsException
from pydantic import ValidationError as PydanticValidationError

class TransactionService:
    def __init__(self, db: Session):
        self.db = db
    def get_all_transactions(self) -> list[TransactionResponse]:
        database_transactions = TransactionOperations.get_all_transactions(self.db)
        try:
           
            transactions: list[TransactionResponse] = [TransactionResponse.from_orm(c) for c in database_transactions]
        except PydanticValidationError as e:
            raise FailedToConvertTransactionsException("Failed to convert database categories to pydantic model") from e

        return transactions
    def get_transaction_by_id(self, transaction_id: int) -> TransactionResponse | None:
        transaction = TransactionOperations.get_transaction_by_id(self.db, transaction_id)
        if not transaction:
            return None

        return TransactionResponse.from_orm(transaction)