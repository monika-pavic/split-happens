from __future__ import annotations

import logging
from logging import Logger
from datetime import datetime

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db.schemas.settlement import Settlement
from app.models.settlement_model import SettlementCreate
from app.exceptions import DatabaseOperationException, EntityNotFound


class SettlementOperations:
    """Database operations for settlements."""

    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)

    # ========================================================================
    # GET Operations
    # ========================================================================

    def get_settlement_by_id(self, settlement_id: int) -> Settlement:
        """Get a settlement by ID."""
        try:
            settlement = self.db.execute(
                select(Settlement).where(Settlement.id == settlement_id)
            ).scalar_one_or_none()

            if not settlement:
                raise EntityNotFound(f"Settlement {settlement_id} not found")

            return settlement
        except EntityNotFound:
            raise
        except Exception as e:
            self.logger.exception("Failed to get settlement")
            raise DatabaseOperationException("Failed to get settlement") from e

    def get_settlements_for_group(self, group_id: int) -> list[Settlement]:
        """Get all settlements for a group."""
        try:
            settlements = self.db.execute(
                select(Settlement).where(Settlement.group_id == group_id)
            ).scalars().all()

            return list(settlements)
        except Exception as e:
            self.logger.exception("Failed to get settlements for group")
            raise DatabaseOperationException(
                "Failed to get settlements for group"
            ) from e

    def get_pending_settlements(self, group_id: int) -> list[Settlement]:
        """Get all unpaid settlements for a group."""
        try:
            settlements = self.db.execute(
                select(Settlement)
                .where(Settlement.group_id == group_id)
                .where(Settlement.is_paid == False)
            ).scalars().all()

            return list(settlements)
        except Exception as e:
            self.logger.exception("Failed to get pending settlements")
            raise DatabaseOperationException(
                "Failed to get pending settlements"
            ) from e

    # ========================================================================
    # CREATE Operations
    # ========================================================================

    def create_settlement(self, settlement_data: SettlementCreate) -> Settlement:
        """
        Create a single settlement.

        NOTE: Uses flush(), not commit(). Settlement creation is typically called from
        settlement_routes.py which handles commit after all settlements are created.
        This allows atomicity: all settlements created together or none at all.
        """
        try:
            settlement = Settlement(
                group_id=settlement_data.group_id,
                payer_id=settlement_data.payer_id,
                receiver_id=settlement_data.receiver_id,
                amount=settlement_data.amount,
                is_paid=False,
            )
            self.db.add(settlement)
            self.db.flush()  # Persist to DB but don't commit; caller handles commit
            self.logger.info(f"Created settlement {settlement.id}")
            return settlement
        except Exception as e:
            self.logger.exception("Failed to create settlement")
            raise DatabaseOperationException("Failed to create settlement") from e

    def create_settlements(
        self, settlements_data: list[SettlementCreate]
    ) -> list[Settlement]:
        """
        Create multiple settlements (bulk operation).

        NOTE: Uses flush(), not commit(). Caller is responsible for commit/rollback.
        This enables batch atomicity: all settlements created in one transaction or none.
        """
        if not settlements_data:
            return []

        try:
            settlements = [
                Settlement(
                    group_id=s.group_id,
                    payer_id=s.payer_id,
                    receiver_id=s.receiver_id,
                    amount=s.amount,
                    is_paid=False,
                )
                for s in settlements_data
            ]
            self.db.add_all(settlements)
            self.db.flush()  # Queue to DB but don't commit; caller handles commit
            self.logger.info(f"Created {len(settlements)} settlements")
            return settlements
        except Exception as e:
            self.logger.exception("Failed to create settlements")
            raise DatabaseOperationException("Failed to create settlements") from e

    # ========================================================================
    # PATCH Operations
    # ========================================================================

    def mark_settlement_paid(self, settlement_id: int) -> Settlement:
        """Mark a settlement as paid."""
        try:
            settlement = self.get_settlement_by_id(settlement_id)
            settlement.is_paid = True
            settlement.date_paid = datetime.utcnow()
            self.db.flush()
            self.logger.info(f"Marked settlement {settlement_id} as paid")
            return settlement
        except Exception as e:
            self.logger.exception("Failed to mark settlement as paid")
            raise DatabaseOperationException(
                "Failed to mark settlement as paid"
            ) from e

    # ========================================================================
    # DELETE Operations
    # ========================================================================

    def delete_settlement(self, settlement_id: int) -> None:
        """Delete a settlement."""
        try:
            settlement = self.get_settlement_by_id(settlement_id)
            self.db.delete(settlement)
            self.db.flush()
            self.logger.info(f"Deleted settlement {settlement_id}")
        except Exception as e:
            self.logger.exception("Failed to delete settlement")
            raise DatabaseOperationException("Failed to delete settlement") from e