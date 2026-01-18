from __future__ import annotations
from typing import Dict, List
from typing import Iterable
from models.transaction_model import Transaction_Calculation
#from core.logger import get_logger

#logger = get_logger(__name__)


def _to_cents(amount) -> int:

    return int(round(float(amount) * 100))


def compute_balances(transactions) -> Dict[int, int]:
    balances: Dict[int, int] = {}

    for tx in transactions:
        if tx.amount is None:
            continue

        payer_id = tx.user_id
        tx_amount_cents = _to_cents(tx.amount)

        balances[payer_id] = balances.get(payer_id, 0) + tx_amount_cents

        for debit in (tx.debits or []):
            if debit.amount is None:
                continue

            uid = debit.user_id
            debit_cents = _to_cents(debit.amount)
            balances[uid] = balances.get(uid, 0) - debit_cents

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

        if debt <= eps_cents:
            i += 1
        if credit <= eps_cents:
            j += 1

    return payments
class SettlementService:
    def __init__(self):
        pass

    def calculate_settlements(self, transaction: Transaction_Calculation) -> List[dict]:
        #logger.info("Settlement: calculate_settlements started (tx_count=%d)", len(transactions))

        balances = compute_balances(transaction)
        payments = settle(balances)

        #logger.info("Settlement: finished (payments=%d)", len(payments))
        return payments
