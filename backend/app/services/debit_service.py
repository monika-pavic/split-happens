from sqlalchemy.orm import Session
from decimal import Decimal
from db.operations.debit_operation import DebitOperations
from models.debit_model import DebitResponse
from exceptions import FailedToConvertDebitsException, DebitNotFoundException, DatabaseOperationException
from pydantic import ValidationError as PydanticValidationError

class DebitService:
    def __init__(self, db: Session):
        self.db = db

    def get_debit_by_id(self, debit_id: int) -> DebitResponse:
        debit = DebitOperations.get_debit_by_id(self.db, debit_id)
        if not debit:
                raise DebitNotFoundException(f"Debit with id {debit_id} not found")
        try:
            return DebitResponse.from_orm(debit)
        except PydanticValidationError as e:
            raise FailedToConvertDebitsException("Failes to convert debit to response model") from e
        
    def get_debits_for_user(self, user_id: int) -> list[DebitResponse]:
        debits = DebitOperations.get_debits_for_user(self.db)
        try:
            return [DebitResponse.from_orm(d) for d in debits]
        except PydanticValidationError as e:
            raise FailedToConvertDebitsException("Failed to convert user debits") from e
        
    def get_debits_for_transaction(self, transaction_id: int) -> list[DebitResponse]:
        debits = DebitOperations.get_debits_for_transaction(self.db)
        try:
            return [DebitResponse.from_orm(d) for d in debits]
        except PydanticValidationError as e:
            raise FailedToConvertDebitsException("Failed to convert user debits") from e

    def get_total_debt_for_user(self, user_id: int) -> Decimal:
        debits = DebitOperations.get_total_debt_for_user(self.db, user_id)

        total = sum(d.amount for d in debits)

        return total.quantize(Decimal("0.01")) #für 2 Nachkommastellen

        
    def update_debit_amount(self, debit_id: int, amount: Decimal) -> DebitResponse:
        debit = DebitOperations.update_debit(self.db, debit_id)

        if not debit:
            raise DebitNotFoundException(f"Debit with id {debit_id} not found")

        debit.amount = amount

        try:
            self.db.commit()
            self.db.refresh(debit)
            return DebitResponse.from_orm(debit)

        except PydanticValidationError as e:
            raise FailedToConvertDebitsException(
                "Failed to convert updated debit"
            ) from e

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to update debit"
            ) from e