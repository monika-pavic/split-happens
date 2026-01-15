from sqlalchemy.orm import Session
from db.operations import TransactionOperations
from models import TransactionResponse, TransactionCreate, TransactionUpdate
from exceptions import FailedToConvertTransactionsException , DatabaseOperationException, TransactionNotFoundException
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
    
    def create_transaction(self,transaction_data: TransactionCreate) -> TransactionResponse:
        try:
            new_transaction = TransactionOperations.create_transaction(self.db,transaction_data)
            return TransactionResponse.from_orm(new_transaction)

        except PydanticValidationError as e:
            raise FailedToConvertTransactionsException("Failed to convert created transaction to response model") from e

        except Exception as e:
            raise DatabaseOperationException("Failed to create transaction") from e
        
    def update_transaction(self, transaction_id: int, transaction_data: TransactionUpdate) -> TransactionResponse:
        transaction = TransactionOperations.update_transaction(self.db, transaction_id, transaction_data)
        if not transaction:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")

        try:
            self.db.commit()
            self.db.refresh(transaction)
            return TransactionResponse.from_orm(transaction)

        except PydanticValidationError as e:
            raise FailedToConvertTransactionsException(
                "Failed to convert updated transaction"
            ) from e

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to update transaction"
            ) from e

            

    def delete_transaction(self, transaction_id: int) -> None:
        deleted = TransactionOperations.delete_transaction(self.db,transaction_id)

        if not deleted:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")