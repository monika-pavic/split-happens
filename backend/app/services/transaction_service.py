from sqlalchemy.orm import Session
from pydantic import ValidationError as PydanticValidationError
from services.debit_service import DebitService
from db.operations.debit_operations import DebitOperations
from db.operations.transaction_operations import TransactionOperations
from db.operations.group_operations import GroupOperations
from decimal import Decimal, TransactionUpdate
from exceptions import FailedToGetTransactionsException , DatabaseOperationException, TransactionNotFoundException

from models.transaction_model import (
    TransactionCreate,
    TransactionResponse,
    TransactionUpdate,
    Transaction_Calculation,
)


class TransactionService:
    def __init__(self, db: Session, debit_service: DebitService):
        self.db = db
        self.debit_service = debit_service

    def get_all_transactions(self) -> list[TransactionResponse]:
        database_transactions = TransactionOperations.get_all_transactions(self.db)
        try:

            transactions: list[TransactionResponse] = [TransactionResponse.from_orm(c) for c in database_transactions]
        except PydanticValidationError as e:
            raise FailedToGetTransactionsException("Failed to convert database categories to pydantic model") from e

        return transactions
    def get_transaction_by_id(self, transaction_id: int) -> TransactionResponse | None:
        transaction = TransactionOperations.get_transaction_by_id(self.db, transaction_id)
        if not transaction:
            return None

        return TransactionResponse.from_orm(transaction)
    
    def create_transaction(self,transaction_data: TransactionCreate) -> TransactionResponse:
        try:
            new_transaction = TransactionOperations.create_transaction(self.db,transaction_data)
            
           
            participant_ids = [1, 2, 3, 4]

            #GroupOperations.get_group_members(self.db, transaction_data.group_id)
        
        # if not participant_ids:
        #         raise DatabaseOperationException("Group has no members")
                

            transaction_infos = Transaction_Calculation(
                    user_id=transaction_data.user_id,
                    amount=transaction_data.amount,
                    group_id=transaction_data.group_id,
                    transaction_participants=participant_ids,
                    transaction_id=new_transaction.id)
            debit_service = DebitService(self.db)
            debit_service.calculate_settlements(transaction_infos)

            
            return TransactionResponse.from_orm(new_transaction)

        except PydanticValidationError as e:
            raise FailedToGetTransactionsException("Failed to convert created transaction to response model") from e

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
            raise FailedToGetTransactionsException(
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