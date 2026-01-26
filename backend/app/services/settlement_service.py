from __future__ import annotations
from typing import Dict, List
from typing import Iterable
from models.transaction_model import Transaction_Calculation
from db.schemas.transactions import Transaction
from collections import defaultdict
#from core.logger import get_logger
#logger = get_logger(__name__)


def _to_cents(amount) -> int:

    return int(round(float(amount) * 100))


def compute_balances(transactions) -> Dict[int, int]:
    balances: Dict[int, int] = {}

    for tx in transactions:
        if tx.amount is None:
            continue

        amount_cents = _to_cents(tx.amount)

        # Teilnehmer = Zahler + alle Schuldner
        participants = {tx.user_id}
        for debit in (tx.debits or []):
            participants.add(debit.user_id)

        share = amount_cents // len(participants)

        # Eigenanteil für ALLE
        for uid in participants:
            balances[uid] = balances.get(uid, 0) - share

        # Zahler bekommt Zahlung gutgeschrieben
        balances[tx.user_id] += amount_cents

    return balances




def settle(balances: Dict[int, int], eps_cents: int = 0) -> List[dict]:
    """
    Create settlement payments from balances (in cents).
    Returns list of {from, to, amount_cents}.
    """
    creditors = [(u, b) for u, b in balances.items() if b > eps_cents]
    debtors = [(u, -b) for u, b in balances.items() if b < -eps_cents]  # positiv machen

    creditors.sort(key=lambda x: x[1], reverse=True)
    debtors.sort(key=lambda x: x[1], reverse=True)

    i = j = 0
    payments: List[dict] = []

    while i < len(debtors) and j < len(creditors):
        debtor_id, debt = debtors[i]
        creditor_id, credit = creditors[j]

        x = min(debt, credit)

        payments.append({"from": debtor_id, "to": creditor_id, "amount_cents": x})

        debt -= x
        credit -= x

        debtors[i] = (debtor_id, debt)
        creditors[j] = (creditor_id, credit)

        if debt == 0:
            i += 1
        if credit == 0:
            j += 1

    return payments
class SettlementService:
    def __init__(self):
        pass

    def calculate_settlements(self, transactions: Iterable[Transaction]) -> List[dict]:
        balances = compute_balances(transactions)
        payments_cents = settle(balances)

        payments_euro: List[dict] = []
        for p in payments_cents:
            payments_euro.append({
                "from": p["from"],
                "to": p["to"],
                "amount": round(p["amount_cents"] / 100, 2)
            })

        return payments_euro
    
