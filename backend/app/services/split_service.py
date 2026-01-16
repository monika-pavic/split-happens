from typing import List
from db.schemas.debits import Debit
from services.settlement_service import _to_cents


def build_equal_split_debits(
    total_amount: float,
    participant_ids: List[int],
) -> List[Debit]:
    n = len(participant_ids)
    if n == 0:
        return []

    total_cents = _to_cents(total_amount)
    base_share = total_cents // n
    remainder = total_cents % n

    debits: List[Debit] = []

    for i, uid in enumerate(participant_ids):
        share = base_share
        if i < remainder:
            share += 1  # Restcent verteilen

        debits.append(
            Debit(
                user_id=uid,
                amount=share / 100
            )
        )

    return debits
