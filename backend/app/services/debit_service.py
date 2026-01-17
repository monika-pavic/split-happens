from sqlalchemy.orm import Session
from decimal import Decimal
from db.operations.debit_operation import DebitOperations
from models.debit_model import DebitResponse
from exceptions import FailedToGetDebitsException, DebitNotFoundException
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
            raise FailedToGetDebitsException("Failes to convert debit to response model") from e
        
    def get_debits_for_user(self, user_id: int) -> list[DebitResponse]:
        debits = DebitOperations.get_debits_for_user(self.db, user_id)
        try:
            return [DebitResponse.from_orm(d) for d in debits]
        except PydanticValidationError as e:
            raise FailedToGetDebitsException("Failed to convert user debits") from e
        
    def get_debits_for_transaction(self, transaction_id: int) -> list[DebitResponse]:
        debits = DebitOperations.get_debits_for_transaction(self.db, transaction_id)
        try:
            return [DebitResponse.from_orm(d) for d in debits]
        except PydanticValidationError as e:
            raise FailedToGetDebitsException("Failed to convert user debits") from e

    def get_total_debt_for_user(self, user_id: int) -> Decimal:
        debits = DebitOperations.get_total_debt_for_user(self.db, user_id)

        total = sum(
        (Decimal(d.amount) for d in debits),Decimal("0.00")  
    )

        return total.quantize(Decimal("0.01")) #für 2 Nachkommastellen
