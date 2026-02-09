from decimal import Decimal
from typing import List, Dict
from sqlalchemy.orm import Session

from services.balance_service import BalanceService


def settle(balances: Dict[int, int]) -> List[dict]:
    """
    Berechnet minimale Zahlungen zwischen Nutzern basierend auf deren Balances.

    Input:
        balances = {
            user_id: balance_in_cents
        }

    Beispiel:
        {
            1: +2000   -> User 1 bekommt 20€
            2: -1000   -> User 2 schuldet 10€
            3: -1000   -> User 3 schuldet 10€
        }

    Output:
        [
            {"from": 2, "to": 1, "amount": 10.0},
            {"from": 3, "to": 1, "amount": 10.0}
        ]
    """

    # Gläubiger: haben positive Balance (bekommen Geld)
    creditors = [(u, b) for u, b in balances.items() if b > 0]

    # Schuldner: haben negative Balance (schulden Geld)
    # Betrag wird positiv gemacht
    debtors = [(u, -b) for u, b in balances.items() if b < 0]

    # Sortiere:
    # größter Gläubiger zuerst
    creditors.sort(key=lambda x: x[1], reverse=True)

    # größter Schuldner zuerst
    debtors.sort(key=lambda x: x[1], reverse=True)

    i = j = 0
    payments: List[dict] = []

    # Greedy-Algorithmus:
    # Größter Schuldner zahlt größten Gläubiger
    while i < len(debtors) and j < len(creditors):
        debtor_id, debt = debtors[i]
        creditor_id, credit = creditors[j]

        # kleinster gemeinsamer Betrag
        x = min(debt, credit)

        payments.append({
            "from": debtor_id,
            "to": creditor_id,
            "amount": round(x / 100, 2),  # zurück in Euro
        })

        # Beträge reduzieren
        debt -= x
        credit -= x

        debtors[i] = (debtor_id, debt)
        creditors[j] = (creditor_id, credit)

        # Wenn Schuldner ausgeglichen ist → nächster
        if debt == 0:
            i += 1

        # Wenn Gläubiger ausgeglichen ist → nächster
        if credit == 0:
            j += 1

    return payments


class SettlementService:
    """
    Service für:
    1. Berechnung von Settlement-Vorschlägen
    2. Verbuchung echter Zahlungen zwischen Nutzern
    """

    def calculate_settlements(
        self,
        balances: Dict[int, Decimal],
    ) -> List[dict]:
        """
        Berechnet Settlement-Vorschläge basierend auf GroupBalance.

        Parameter:
            balances = {
                user_id: Decimal(balance)
            }

        Beispiel:
            {
                1: Decimal("20.00"),
                2: Decimal("-10.00"),
                3: Decimal("-10.00")
            }

        Rückgabe:
            Liste von Zahlungen:
            [
                {"from": 2, "to": 1, "amount": 10.0},
                {"from": 3, "to": 1, "amount": 10.0}
            ]
        """

        # Umwandlung in Cent zur Vermeidung von Rundungsfehlern
        balances_cents = {
            uid: int(balance * 100)
            for uid, balance in balances.items()
        }

        return settle(balances_cents)

    def settle_payment(
        self,
        db: Session,
        group_id: int,
        from_user: int,
        to_user: int,
        amount: Decimal,
    ):
        """
        Verbucht eine echte Zahlung zwischen zwei Nutzern.

        Beispiel:
            User 2 zahlt User 1 → 10€

        Vorher:
            User 1: +10€
            User 2: -10€

        Nachher:
            User 1: 0€
            User 2: 0€

        Logik:
            Schuldner zahlt → Balance steigt
            Gläubiger bekommt Geld → Balance sinkt
        """

        balance_service = BalanceService(db)

        # Schuldner zahlt → seine Balance steigt
        # Beispiel: -10 + 10 = 0
        balance_service.add_to_balance(group_id, from_user, amount)

        # Gläubiger bekommt Geld → seine Balance sinkt
        # Beispiel: +10 - 10 = 0
        balance_service.subtract_from_balance(group_id, to_user, amount)

        # Änderungen in DB speichern
        db.commit()
