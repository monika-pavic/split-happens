from sqlalchemy.orm import Session
from decimal import Decimal, ROUND_HALF_UP
from db.schemas.group_balance import GroupBalance
import logging

logger = logging.getLogger(__name__)


class BalanceService:
    """
    Verwaltet Gruppen-Bilanzen für Benutzer.
    Bietet Methoden zum Abrufen, Hinzufügen und Aktualisieren von Bilanzen.
    """
    def __init__(self, db: Session):
        self.db = db
        self.logger = logger

    def _get_or_create_balance(self, group_id: int, user_id: int) -> GroupBalance:
        """
        Holt oder erstellt eine Bilanz für einen Benutzer in einer Gruppe.
        """
        balance = (
            self.db.query(GroupBalance)
            .filter_by(group_id=group_id, user_id=user_id)
            .first()
        )

        if not balance:
            balance = GroupBalance(
                group_id=group_id,
                user_id=user_id,
                balance=Decimal("0.00"),
            )
            self.db.add(balance)
            self.db.flush()
            self.logger.info(f"Created new balance for user {user_id} in group {group_id}")

        return balance

    def add_to_balance(self, group_id: int, user_id: int, amount: Decimal) -> Decimal:
        """
        Addiert einen Betrag zur Bilanz eines Benutzers in einer Gruppe.
        Gibt die neue Bilanz zurück.
        """
        balance = self._get_or_create_balance(group_id, user_id)
        balance.balance = (balance.balance + Decimal(amount)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        self.db.flush()
        self.logger.debug(f"Updated balance for user {user_id} in group {group_id}: {balance.balance}")
        return balance.balance

    def subtract_from_balance(self, group_id: int, user_id: int, amount: Decimal) -> Decimal:
        """
        Subtrahiert einen Betrag von der Bilanz eines Benutzers in einer Gruppe.
        Gibt die neue Bilanz zurück.
        """
        balance = self._get_or_create_balance(group_id, user_id)
        balance.balance = (balance.balance - Decimal(amount)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        self.db.flush()
        self.logger.debug(f"Subtracted from balance for user {user_id} in group {group_id}: {balance.balance}")
        return balance.balance

    def get_balance(self, group_id: int, user_id: int) -> Decimal:
        """
        Holt die aktuelle Bilanz eines Benutzers in einer Gruppe.
        """
        balance = (
            self.db.query(GroupBalance)
            .filter_by(group_id=group_id, user_id=user_id)
            .first()
        )
        return balance.balance if balance else Decimal("0.00")

    def get_group_balances(self, group_id: int) -> dict[int, Decimal]:
        """
        Holt alle Bilanzen für eine Gruppe.
        Returns: {user_id: balance}
        """
        balances = (
            self.db.query(GroupBalance)
            .filter_by(group_id=group_id)
            .all()
        )
        return {b.user_id: b.balance for b in balances}

    def reset_balance(self, group_id: int, user_id: int) -> None:
        """
        Setzt die Bilanz eines Benutzers in einer Gruppe auf 0.00 zurück.
        """
        balance = self._get_or_create_balance(group_id, user_id)
        balance.balance = Decimal("0.00")
        self.db.flush()
        self.logger.info(f"Reset balance for user {user_id} in group {group_id}")

    def bulk_update_balances(self, group_id: int, balance_changes: dict[int, Decimal]) -> None:
        """
        Aktualisiert mehrere Bilanzen auf einmal (z.B. nach Settlement/Transaction).
        balance_changes: {user_id: amount_to_add}
        """
        for user_id, amount in balance_changes.items():
            self.add_to_balance(group_id, user_id, amount)
        self.logger.info(f"Bulk updated {len(balance_changes)} balances in group {group_id}")
