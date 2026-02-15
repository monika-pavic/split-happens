from sqlalchemy.orm import Session
from decimal import Decimal, ROUND_HALF_UP
from typing import List
import logging
from logging import Logger

from app.db.schemas.balance import Balance
from app.db.operations.debit_operation import DebitOperations
from app.models.debit_model import DebitCreate
from app.models.transaction_model import Transaction_Calculation

module_logger = logging.getLogger(__name__)


class BalanceService:
    """
    Manages group balances and expense allocation for users.
    
    Responsibilities:
    - Calculate debits (equal splits across participants)
    - Persist debits and update balances atomically
    - Get/add/subtract balances with proper rounding (cents precision)
    """

    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        # Allow injection of a logger (e.g. from the caller); fall back to module logger
        self.logger = logger or module_logger
        self.debit_ops = DebitOperations(db, logger=self.logger)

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
    # GET Operations
    # ========================================================================

    def _get_or_create_balance(self, group_id: int, user_id: int) -> Balance:
        """Gets or creates a balance entry for a user in a group."""
        balance = (
            self.db.query(Balance)
            .filter_by(group_id=group_id, user_id=user_id)
            .first()
        )

        if not balance:
            balance = Balance(
                group_id=group_id,
                user_id=user_id,
                amount=Decimal("0.00"),
            )
            self.db.add(balance)
            self.db.flush()
            self.logger.info(f"Created new balance for user {user_id} in group {group_id}")

        return balance
    
    def get_my_balance_in_group(self, user_id: int, group_id: int) -> Balance | None:
        """
        Get balance object for a single user in a single group.
        """
        return (
            self.db.query(Balance)
            .filter_by(user_id=user_id, group_id=group_id)
            .first()
        )


    def add_to_balance(self, group_id: int, user_id: int, amount: Decimal) -> Decimal:
        """
        Adds an amount to a user's balance in a group.
        Returns the new balance.
        """
        balance = self._get_or_create_balance(group_id, user_id)
        balance.amount = (balance.amount + Decimal(amount)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        self.db.flush()
        self.logger.debug(f"Updated balance for user {user_id} in group {group_id}: {balance.amount}")
        return balance.amount

    def subtract_from_balance(self, group_id: int, user_id: int, amount: Decimal) -> Decimal:
        """
        Subtracts an amount from a user's balance in a group.
        Returns the new balance.
        """
        balance = self._get_or_create_balance(group_id, user_id)
        balance.amount = (balance.amount - Decimal(amount)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        self.db.flush()
        self.logger.debug(f"Subtracted from balance for user {user_id} in group {group_id}: {balance.amount}")
        return balance.amount

    def get_balance(self, group_id: int, user_id: int) -> Decimal:
        """
        Gets the current balance for a user in a group.
        """
        balance = (
            self.db.query(Balance)
            .filter_by(group_id=group_id, user_id=user_id)
            .first()
        )
        return balance.amount if balance else Decimal("0.00")

    def get_group_balances(self, group_id: int) -> dict[int, Decimal]:
        """
        Gets all balances for a group.
        Returns: {user_id: balance}
        """
        balances = (
            self.db.query(Balance)
            .filter_by(group_id=group_id)
            .all()
        )
        return {b.user_id: b.amount for b in balances}

    def get_user_balances_for_groups(self, user_id: int, group_ids: List[int]) -> dict[int, Decimal]:
        """
        Fetch balances for a specific user across multiple groups in a single query.
        Returns a mapping {group_id: Decimal(amount)}.
        """
        if not group_ids:
            return {}

        balances = (
            self.db.query(Balance)
            .filter(Balance.user_id == user_id, Balance.group_id.in_(group_ids))
            .all()
        )
        return {b.group_id: b.amount for b in balances}

    def reset_balance(self, group_id: int, user_id: int) -> None:
        """Resets a user's balance in a group to 0.00."""
        balance = self._get_or_create_balance(group_id, user_id)
        balance.amount = Decimal("0.00")
        self.db.flush()
        self.logger.info(f"Reset balance for user {user_id} in group {group_id}")

    def bulk_update_balances(self, group_id: int, balance_changes: dict[int, Decimal]) -> None:
        """Updates multiple balances at once (e.g., after settlement/transaction).
        
        Args:
            balance_changes: {user_id: amount_to_add}
        """
        for user_id, amount in balance_changes.items():
            self.add_to_balance(group_id, user_id, amount)
        self.logger.info(f"Bulk updated {len(balance_changes)} balances in group {group_id}")

    # ========================================================================
    # Calculation & Allocation Operations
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

    def allocate_expense(
        self,
        group_id: int,
        tx_calculation: Transaction_Calculation,
    ) -> List[DebitCreate]:
        """
        Allocate expense: calculate debits, persist them, and update balances atomically.
        
        Args:
            group_id: ID of the group
            tx_calculation: Transaction_Calculation with expense details
        
        Returns:
            List of created debits
        """
        try:
            # Calculate debits
            # Calculate debits
            debits = self.calculate_debits(tx_calculation)

            if debits:
                self.debit_ops.create_debits(debits)

            # --- FIXED PAYER CREDIT LOGIC ---
            participants = list(tx_calculation.transaction_participants or [])
            if participants:
                share = Decimal(str(tx_calculation.amount)) / Decimal(len(participants))
                share = share.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            else:
                share = Decimal("0.00")

            payer_credit = Decimal(str(tx_calculation.amount)) - share

            self.subtract_from_balance(
                group_id=group_id,
                user_id=tx_calculation.user_id,
                amount=payer_credit,
            )

            # Each participant/debtor gets charged
            for debit in debits:
                self.add_to_balance(
                    group_id=group_id,
                    user_id=debit.user_id,
                    amount=debit.amount,
                )


            # Persist balance changes
            try:
                self.db.flush()
                self.db.commit()
            except Exception:
                # Ensure we rollback if commit fails
                self.db.rollback()
                raise

            self.logger.info(f"Allocated expense of {tx_calculation.amount} in group {group_id} with {len(debits)} debits")
            return debits

        except Exception:
            # If anything goes wrong, ensure DB rollback to avoid partial state
            try:
                self.db.rollback()
            except Exception:
                pass
            self.logger.exception("Failed to allocate expense")
            raise

