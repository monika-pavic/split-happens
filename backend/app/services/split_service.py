from typing import List
from db.schemas.debits import Debit


def _to_cents(amount) -> int:
    """
    Wandelt Euro in Cent um, um Rundungsfehler zu vermeiden.
    Beispiel:
        10.50 -> 1050
    """
    return int(round(float(amount) * 100))


def build_equal_split_debits(
    total_amount: float,
    participant_ids: List[int],
) -> List[Debit]:
    """
    Teilt einen Betrag gleichmäßig auf alle Teilnehmer auf.

    Rundungslogik:
    - Berechnung erfolgt in Cent
    - Restcent werden auf die ersten Teilnehmer verteilt
    """

    n = len(participant_ids)
    if n == 0:
        return []

    total_cents = _to_cents(total_amount)
    base_share = total_cents // n
    remainder = total_cents % n

    debits: List[Debit] = []

    for i, uid in enumerate(participant_ids):
        share = base_share

        # Restcent verteilen
        if i < remainder:
            share += 1

        debits.append(
            Debit(
                user_id=uid,
                amount=share / 100
            )
        )

    return debits
