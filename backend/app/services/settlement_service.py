from __future__ import annotations

import logging
from logging import Logger
from sqlalchemy.orm import Session

from app.services.calculation_service import CalculationService
from app.db.operations.settlement_operations import SettlementOperations
from app.models.settlement_model import SettlementCreate, SettlementResponse
from app.exceptions import DatabaseOperationException, EntityNotFound
from app.services.balance_service import BalanceService
from app.services.group_service import GroupService
logger = logging.getLogger(__name__)


class SettlementService:
    """
    Manages settlement calculations and persistence for groups.
    Orchestrates CalculationService and SettlementOperations.
    """

    def __init__(self, db: Session, logger: Logger | None = None, group_service: GroupService | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.settlement_ops = SettlementOperations(db, logger=self.logger)
        self.group_service = group_service or GroupService(db, logger=self.logger)
    # ========================================================================
    # GET Service
    # ========================================================================

    def get_group_settlements(self, group_id: int, caller_id: int) -> list[SettlementResponse]:
        """Get all settlements for a group."""
        self.group_service.verify_user_in_group(group_id, caller_id)
        try:
            settlements = self.settlement_ops.get_settlements_for_group(group_id)
            return [
                SettlementResponse.model_validate(s, from_attributes=True)
                for s in settlements
            ]
        except Exception as e:
            self.logger.exception("Failed to fetch settlements")
            raise DatabaseOperationException("Failed to fetch settlements") from e

    def get_pending_settlements(self, group_id: int, caller_id: int) -> list[SettlementResponse]:
        """Get all unpaid settlements for a group."""
        self.group_service.verify_user_in_group(group_id, caller_id)
        try:
            settlements = self.settlement_ops.get_pending_settlements(group_id)
            return [
                SettlementResponse.model_validate(s, from_attributes=True)
                for s in settlements
            ]
        except Exception as e:
            self.logger.exception("Failed to fetch pending settlements")
            raise DatabaseOperationException("Failed to fetch pending settlements") from e

    # ========================================================================
    # CREATE Service
    # ========================================================================

    def calculate_and_persist_settlements(
        self,
        group_id: int,
        caller_id: int,
        subset_users: list[int] | None = None,
    ) -> list[SettlementResponse]:
        """
        Calculate minimal settlements and persist them to database.
        
        Args:
            group_id: ID of the group
            user_balances: Dictionary of user_id -> balance
            subset_users: Optional list of user_ids to settle (if None, uses all)
        
        Returns:
            List of created settlements
        """
        self.group_service.verify_user_in_group(group_id, caller_id)
        try:
            balance_service = BalanceService(self.db)
            user_balances = balance_service.get_group_balances(group_id)

            if not user_balances:
                self.logger.info(f"No balances to settle for group {group_id}")
                return []

            # Calculate minimal payments
            payments = CalculationService.calculate_min_cash_flow_for_group(
                group_id=group_id,
                user_balances=user_balances,
                subset_users=subset_users,
            )

            if not payments:
                self.logger.info(f"No settlements needed for group {group_id}")
                return []

            # Convert to SettlementCreate objects
            settlement_creates = [
                SettlementCreate(
                    group_id=p["group_id"],
                    payer_id=p["payer_id"],
                    receiver_id=p["receiver_id"],
                    amount=p["amount"],
                )
                for p in payments
            ]

            # Persist to database
            created = self.settlement_ops.create_settlements(settlement_creates)
            self.logger.info(f"Created {len(created)} settlements for group {group_id}")
            
            return [
                SettlementResponse.model_validate(s, from_attributes=True)
                for s in created
            ]

        except Exception as e:
            self.logger.exception("Failed to calculate and persist settlements")
            raise DatabaseOperationException("Failed to create settlements") from e

    # ========================================================================
    # UPDATE Service
    # ========================================================================

    def mark_settlement_paid(self, settlement_id: int, caller_id: int) -> SettlementResponse:
        """Mark a settlement as paid."""
        try:
            settlement = self.settlement_ops.get_settlement_by_id(settlement_id)

            if not settlement:
                raise EntityNotFound("Settlement", {"id": settlement_id})

            # Security check: user must belong to the group
            self.group_service.verify_user_in_group(
                settlement.group_id,
                caller_id
            )

            updated = self.settlement_ops.mark_settlement_paid(settlement_id)

            return SettlementResponse.model_validate(updated, from_attributes=True)

        except EntityNotFound:
            raise
        except Exception as e:
            self.logger.exception("Failed to mark settlement as paid")
            raise DatabaseOperationException(
                "Failed to mark settlement as paid"
            ) from e
