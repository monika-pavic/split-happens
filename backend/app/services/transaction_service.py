from sqlalchemy.orm import Session
from db.operations import TransactionOperations
from models import TransactionResponse, TransactionCreate, TransactionUpdate
from exceptions import FailedToGetTransactionsException , DatabaseOperationException, TransactionNotFoundException

class TransactionService:
    def __init__(self, db: Session, transaction_operations=TransactionOperations):
        self.db = db
        self.transaction_operations = transaction_operations


    def get_all_transactions(self) -> list[TransactionResponse]:
        try:
            return self.transaction_operations.get_all_transactions(self.db)
        except Exception as e:
            raise FailedToGetTransactionsException("Failed to retrieve transactions") from e
        

    def get_transaction_by_id(self, transaction_id: int) -> TransactionResponse | None:
        return self.transaction_operations.get_transaction_by_id(self.db, transaction_id)
    


    def create_transaction(self,transaction_data: TransactionCreate) -> TransactionResponse:
        try:
            return self.transaction_operations.create_transaction(self.db,transaction_data)
        except Exception as e:
            raise DatabaseOperationException("Failed to create transaction") from e
        

    def update_transaction(self, transaction_id: int, transaction_data: TransactionUpdate) -> TransactionResponse:
        transaction = self.transaction_operations.update_transaction(self.db, transaction_id, transaction_data)
        if not transaction:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")

        return transaction


    def delete_transaction(self, transaction_id: int) -> None:
        deleted = self.transaction_operations.delete_transaction(self.db,transaction_id)

        if not deleted:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")