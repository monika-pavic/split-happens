from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from sqlalchemy import select, delete

from app.db.schemas.debits import Debit
from app.models import DebitCreate
from app.exceptions import DatabaseOperationException, EntityNotFound


class DebitOperations:
    """Database operations for debits (expense shares)."""

    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)

    # ========================================================================
    # GET Operations
    # ========================================================================

    def get_debit_by_id(self, debit_id: int) -> Debit | None:
        try:
            return self.db.execute(
                select(Debit).where(Debit.id == debit_id)
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to get debit by id") from e

    def get_debits_for_user(self, user_id: int) -> list[Debit]:
        try:
            debits = (
                self.db.execute(
                    select(Debit).where(Debit.user_id == user_id)
                )
                .scalars()
                .all()
            )
            return list(debits)
        except Exception as e:
            raise DatabaseOperationException("Failed to get debits for user") from e

    def get_debits_for_transaction(self, transaction_id: int) -> list[Debit]:
        try:
            debits = (
                self.db.execute(
                    select(Debit).where(Debit.transaction_id == transaction_id)
                )
                .scalars()
                .all()
            )
            return list(debits)
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to get debits for transaction"
            ) from e

    def get_total_debt_for_user(self, user_id: int) -> list[Debit]:
        try:
            result = self.db.execute(
                select(Debit).where(Debit.user_id == user_id)
            )
            return list(result.scalars().all())

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to retrieve debits for user"
            ) from e

    # ========================================================================
    # CREATE Operations
    # ========================================================================

    def create_debits(self, debits_data: list[DebitCreate]) -> list[Debit]:
        """
        Bulk create debits for a transaction (shares of expense for each participant).
        All-or-nothing: commits only if all debits created successfully.
        """
        try:
            # Create ORM objects from Pydantic models
            debits = [
                Debit(
                    amount=d.amount,
                    transaction_id=d.transaction_id,
                    user_id=d.user_id,
                )
                for d in debits_data
            ]

            # Add all debits in one batch
            self.db.add_all(debits)
            # Commit immediately to persist (not just flush)
            # This ensures all debits are in DB for audit trail even if service later fails
            self.db.commit()

            # Refresh ORM objects to get generated ID values
            for d in debits:
                self.db.refresh(d)

            return debits
        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException("Failed to create debits") from e

    # ========================================================================
    # DELETE Operations
    # ========================================================================

    def delete_debit(self, debit_id: int) -> None:
        try:
            debit = self.db.execute(
                select(Debit).where(Debit.id == debit_id)
            ).scalar_one_or_none()

            if not debit:
                raise EntityNotFound("Debit", {"id": debit_id})

            self.db.delete(debit)
            self.db.commit()
            return None

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback deleting debit")
            raise DatabaseOperationException("Failed to delete debit") from e

    def delete_debits_for_transaction(self, transaction_id: int) -> int:
        try:
            result = self.db.execute(
                delete(Debit).where(Debit.transaction_id == transaction_id)
            )
            self.db.commit()
            rowcount = getattr(result, "rowcount", 0)
            return int(rowcount or 0)
        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback deleting debits for transaction")
            raise DatabaseOperationException(
                "Failed to delete debits for transaction"
            ) from e