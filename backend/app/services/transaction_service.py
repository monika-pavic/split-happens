from sqlalchemy.orm import Session
from db.operations import TransactionOperations
from models import TransactionResponse, TransactionCreate, TransactionUpdate
from exceptions import FailedToGetTransactionsException , DatabaseOperationException, TransactionNotFoundException
from pydantic import ValidationError as PydanticValidationError

class TransactionService:
    def __init__(self, db: Session):
        self.db = db
    def get_all_transactions(self) -> list[TransactionResponse]:
        try:
           
            transactions: list[TransactionResponse] = [TransactionResponse.from_orm(c) for c in database_transactions]
        except PydanticValidationError as e:
            raise FailedToGetTransactionsException("Failed to convert database categories to pydantic model") from e

    def get_transaction_by_id(self, transaction_id: int) -> TransactionResponse | None:
        tx = self.transaction_operations.get_transaction_by_id(self.db, transaction_id)
        return self._internal_to_response(tx) if tx else None
    


    def create_transaction(self,transaction_data: TransactionCreate) -> TransactionResponse:
        try:
            new_transaction = TransactionOperations.create_transaction(self.db,transaction_data)
            return TransactionResponse.from_orm(new_transaction)

        except PydanticValidationError as e:
            raise FailedToGetTransactionsException("Failed to convert created transaction to response model") from e

        except Exception as e:
            raise DatabaseOperationException("Failed to create transaction") from e
        
    def update_transaction(self, transaction_id: int, transaction_data: TransactionUpdate) -> TransactionResponse:
        internal_update = self._to_internal_update(transaction_data)
        transaction = self.transaction_operations.update_transaction(
            self.db, transaction_id, internal_update
        )
        if not transaction:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")

        return self._internal_to_response(transaction)


    def delete_transaction(self, transaction_id: int) -> None:
        deleted = self.transaction_operations.delete_transaction(self.db,transaction_id)

        if not deleted:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")