from decimal import Decimal, ROUND_HALF_UP
from typing import List
from sqlalchemy.orm import Session
from models.debit_model import DebitCreate
from db.operations.debit_operations import DebitOperations
from models.transaction_model import Transaction_Calculation

class DebitService:
    def __init__(self, db: Session):
        self.db = db

    def calculate_settlements(
        self,
        transaction: Transaction_Calculation
    ) -> List[DebitCreate]:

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
                amount = total_amount - split_amount
            else:
                amount = -split_amount
        

            debits.append(
                DebitCreate(
                    transaction_id=transaction.transaction_id,
                    user_id=user_id,
                    amount=amount
                )
            )


        DebitOperations.create_debit(self.db, debits)
