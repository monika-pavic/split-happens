from decimal import Decimal, ROUND_HALF_UP
from typing import List
from sqlalchemy.orm import Session
import logging

from app.models.debit_model import DebitCreate
from app.models.transaction_model import Transaction_Calculation
from app.db.operations.debit_operation import DebitOperations

logger = logging.getLogger(__name__)


class DebitService:
    """
    Calculates debits (equal split, cent-accurate) for a transaction.
    Creates DebitCreate objects; can also persist them via DebitOperations.
    """

    def __init__(self, db: Session, debit_ops: DebitOperations | None = None):
        self.db = db
        self.debit_ops = debit_ops or DebitOperations(db, logger=logger)
        self.logger = logger

    # ========================================================================
    # Utility Methods
    # ========================================================================

    @staticmethod
    def _to_cents(amount: Decimal) -> int:
        """Convert Decimal to cents (int) with proper rounding."""
        return int((Decimal(amount) * Decimal("100")).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

    @staticmethod
    def _from_cents(cents: int) -> Decimal:
        """Convert cents (int) back to Decimal with 2 decimal places."""
        return (Decimal(cents) / Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    # ========================================================================
    # Calculation Operations
    # ========================================================================

    def calculate_debits(self, tx: Transaction_Calculation) -> List[DebitCreate]:
        """
        Calculate debits (equal split) for a transaction.
        Excludes the payer from debits.
        
        Args:
            tx: Transaction_Calculation object with participants
            
        Returns:
            List of DebitCreate objects
        """
        participants = list(tx.transaction_participants or [])
        if not participants:
            self.logger.warning(f"Transaction {tx.transaction_id} has no participants")
            return []

        # Convert total amount to cents for precise calculation
        total = Decimal(str(tx.amount))
        total_cents = self._to_cents(total)
        
        # Calculate base share and remainder
        n = len(participants)
        base_cents = total_cents // n
        remainder_cents = total_cents % n

        debits: List[DebitCreate] = []
        
        for i, uid in enumerate(participants):
            # Skip creating a debit for the payer (payer is credited elsewhere)
            if uid == tx.user_id:
                continue

            # Distribute remainder among first participants
            share_cents = base_cents + (1 if i < remainder_cents else 0)
            share_euro = self._from_cents(share_cents)

            debits.append(
                DebitCreate(
                    transaction_id=tx.transaction_id,
                    user_id=uid,
                    amount=share_euro,
                )
            )
            
            self.logger.debug(f"Calculated debit for user {uid}: {share_euro}")

        return debits

    # ========================================================================
    # Persistence Operations
    # ========================================================================

    def persist_debits(self, debit_payloads: List[DebitCreate]) -> None:
        """
        Persist debits to the database.
        
        Args:
            debit_payloads: List of DebitCreate objects to persist
        """
        if not debit_payloads:
            return
        
        try:
            self.debit_ops.create_debits(debit_payloads)
            self.logger.info(f"Persisted {len(debit_payloads)} debits")
        except Exception as e:
            self.logger.exception("Failed to persist debits")
            raise


