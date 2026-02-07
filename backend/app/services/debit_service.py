from decimal import Decimal, ROUND_HALF_UP
from typing import List
from sqlalchemy.orm import Session
<<<<<<< HEAD
from models.debit_model import DebitCreate
from db.operations.debit_operations import DebitOperations
from models.transaction_model import Transaction_Calculation
=======
from decimal import Decimal
from db.operations.debit_operation import DebitOperations
from models.debit_model import DebitResponse
from models.user_model import UserResponse
from models import InternalDebit
from models.custom_types import UserRole, to_public_user_role
from exceptions import FailedToGetDebitsException, DebitNotFoundException
>>>>>>> ref/backend

class DebitService:
    def __init__(self, db: Session, debit_ops=DebitOperations):
        self.db = db
        self.debit_ops = debit_ops

    def _internal_to_response(self, internal: InternalDebit) -> DebitResponse:
        user = internal.user
        return DebitResponse(
            id=internal.id,
            amount=internal.amount,
            transaction_id=internal.transaction.id,
            user=UserResponse(
                id=user.id,
                username=(user.username or ""),
                email=(user.email or ""),
                firstname=(user.firstname or ""),
                lastname=(user.lastname or ""),
                role=to_public_user_role(
                    user.role_id if isinstance(getattr(user, "role_id", None), UserRole) else None
                ),
            ),
        )

<<<<<<< HEAD
    def calculate_settlements(
        self,
        transaction: Transaction_Calculation
    ) -> List[DebitCreate]:
        print("🔥 DebitService.calculate_settlements CALLED")

        participants = transaction.transaction_participants
        total_amount = transaction.amount
        payer_id = transaction.user_id

        if not participants:
            raise ValueError("Transaction has no participants")

        split_amount = (total_amount / Decimal(len(participants))).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        debits: List[DebitCreate] = []

        for user_id in participants:
            if user_id == payer_id:
                continue
        

            debits.append(
                DebitCreate(
                    transaction_id=transaction.transaction_id,
                    user_id=user_id,
                    amount=split_amount
                )
            )
=======
    def get_debit_by_id(self, debit_id: int) -> DebitResponse:
        debit = self.debit_ops.get_debit_by_id(self.db, debit_id)
        if not debit:
                raise DebitNotFoundException(f"Debit with id {debit_id} not found")

        return self._internal_to_response(debit)
        
    def get_debits_for_user(self, user_id: int) -> list[DebitResponse]:
        try:
            debits: list[InternalDebit] = self.debit_ops.get_debits_for_user(self.db, user_id)
            return [self._internal_to_response(d) for d in debits]
        except Exception as e:
            raise FailedToGetDebitsException("Failed to retrieve user debits") from e
        
    def get_debits_for_transaction(self, transaction_id: int) -> list[DebitResponse]:
        try:
            debits: list[InternalDebit] = self.debit_ops.get_debits_for_transaction(
                self.db, transaction_id
            )
            return [self._internal_to_response(d) for d in debits]
        except Exception as e:
            raise FailedToGetDebitsException("Failed to retrieve transaction debits") from e

    def get_total_debt_for_user(self, user_id: int) -> Decimal:
        debits = self.debit_ops.get_total_debt_for_user(self.db, user_id)
>>>>>>> ref/backend


        DebitOperations.create_debit(self.db, debits)
