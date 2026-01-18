 # list of dict to return wiht:
    # Userid
    # GroupId
    # Debit
from models.transaction_model import Transaction_Calculation
from decimal import Decimal, ROUND_HALF_UP
from typing import List

class DebitService:
    def __init__(self):
        pass

    def calculate_settlements(self, transaction: Transaction_Calculation) -> List[dict]:
        participants = transaction.transaction_participants
        total_amount = transaction.amount
        payer_id = transaction.user_id

        if not participants:
            raise ValueError("Transaction has no participants")

        split_amount = (total_amount / Decimal(len(participants))).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

        settlements = []

        for user_id in participants:
            if user_id == payer_id:
                # Zahler bekommt Geld
                debit = total_amount - split_amount
            else:
                # Teilnehmer schulden ihren Anteil
                debit = -split_amount

            settlements.append({
                "user_id": user_id,
                "group_id": transaction.group_id,
                "transaction_id":transaction.transaction_id,
                "debit": debit
            })

        return settlements
