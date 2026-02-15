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
        try:
            settlement = self.db.execute(
                select(Settlement).where(Settlement.id == settlement_id)
            ).scalar_one_or_none()

            if not settlement:
                raise EntityNotFound("Settlement", {"id": settlement_id})

            return settlement

        except EntityNotFound:
            raise
        except Exception as e:
            self.logger.exception("Failed to get settlement")
            raise DatabaseOperationException("Failed to get settlement") from e

    def get_settlements_for_group(self, group_id: int) -> list[Settlement]:
        try:
            settlements = self.db.execute(
                select(Settlement)
                .where(Settlement.group_id == group_id)
            ).scalars().all()

            return list(settlements)

        except Exception as e:
            self.logger.exception("Failed to get settlements for group")
            raise DatabaseOperationException(
                "Failed to get settlements for group"
            ) from e

    def get_pending_settlements(self, group_id: int) -> list[Settlement]:
        """
        Correct boolean filtering for unpaid settlements.
        """
        try:
            settlements = self.db.execute(
                select(Settlement)
                .where(Settlement.group_id == group_id)
                .where(Settlement.is_paid.is_(False))
            ).scalars().all()

            return list(settlements)

        except Exception as e:
            self.logger.exception("Failed to get pending settlements")
            raise DatabaseOperationException(
                "Failed to get pending settlements"
            ) from e

    # ========================================================================
    # DELETE Operations
    # ========================================================================

    def delete_pending_settlements(self, group_id: int) -> None:
        """
        Delete all unpaid settlements for a group.
        """
        try:
            self.db.query(Settlement)\
                .filter(Settlement.group_id == group_id)\
                .filter(Settlement.is_paid.is_(False))\
                .delete(synchronize_session=False)

            self.db.flush()

            self.logger.info(f"Deleted pending settlements for group {group_id}")

        except Exception as e:
            self.logger.exception("Failed to delete pending settlements")
            raise DatabaseOperationException(
                "Failed to delete pending settlements"
            ) from e

    # ========================================================================
    # CREATE Operations
    # ========================================================================

    def create_settlement(self, settlement_data: SettlementCreate) -> Settlement:
        try:
            settlement = Settlement(
                group_id=settlement_data.group_id,
                payer_id=settlement_data.payer_id,
                receiver_id=settlement_data.receiver_id,
                amount=settlement_data.amount,
                is_paid=False,
            )
            self.db.add(settlement)
            self.db.flush()

            self.logger.info(f"Created settlement {settlement.id}")
            return settlement

        except Exception as e:
            self.logger.exception("Failed to create settlement")
            raise DatabaseOperationException("Failed to create settlement") from e

    def create_settlements(
        self,
        settlements_data: list[SettlementCreate],
    ) -> list[Settlement]:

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
            self.db.flush()

            self.logger.info(f"Created {len(settlements)} settlements")
            return settlements

        except Exception as e:
            self.logger.exception("Failed to create settlements")
            raise DatabaseOperationException("Failed to create settlements") from e

    # ========================================================================
    # PATCH Operations
    # ========================================================================

    def mark_settlement_paid(self, settlement_id: int) -> Settlement:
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
