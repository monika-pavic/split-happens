from sqlalchemy.orm import Session
from decimal import Decimal
from db.operations.debit_operation import DebitOperations
from models.debit_model import DebitResponse
from exceptions import FailedToGetDebitsException, DebitNotFoundException

class DebitService:
    def __init__(self, db: Session, debit_ops=DebitOperations):
        self.db = db
        self.debit_ops = debit_ops

    def get_debit_by_id(self, debit_id: int) -> DebitResponse:
        debit = self.debit_ops.get_debit_by_id(self.db, debit_id)
        if not debit:
                raise DebitNotFoundException(f"Debit with id {debit_id} not found")

        return debit
        
    def get_debits_for_user(self, user_id: int) -> list[DebitResponse]:
        try:
            return self.debit_ops.get_debits_for_user(self.db, user_id)
        except Exception as e:
            raise FailedToGetDebitsException("Failed to retrieve user debits") from e
        
    def get_debits_for_transaction(self, transaction_id: int) -> list[DebitResponse]:
        try:
            return self.debit_ops.get_debits_for_transaction(self.db, transaction_id)
        except Exception as e:
            raise FailedToGetDebitsException("Failed to retrieve transaction debits") from e

    def get_total_debt_for_user(self, user_id: int) -> Decimal:
        debits = self.debit_ops.get_total_debt_for_user(self.db, user_id)

        total = sum(
        (Decimal(d.amount) for d in debits),Decimal("0.00")  
    )

        return total.quantize(Decimal("0.01")) #für 2 Nachkommastellen
