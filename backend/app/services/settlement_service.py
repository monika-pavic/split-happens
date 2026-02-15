from __future__ import annotations

import logging
from logging import Logger
from decimal import Decimal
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
    """

    def __init__(
        self,
        db: Session,
        logger: Logger | None = None,
        group_service: GroupService | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.settlement_ops = SettlementOperations(db, logger=self.logger)
        self.group_service = group_service or GroupService(db, logger=self.logger)
    # ========================================================================
    # GET Service
    # ========================================================================

    def get_group_settlements(self, group_id: int, caller_id: int) -> list[SettlementResponse]:
        self.group_service.validate_user_is_group_member(group_id, caller_id)

        settlements = self.settlement_ops.get_settlements_for_group(group_id)
        return [SettlementResponse.model_validate(s, from_attributes=True) for s in settlements]

    def get_pending_settlements(self, group_id: int, caller_id: int) -> list[SettlementResponse]:
        self.group_service.validate_user_is_group_member(group_id, caller_id)

        settlements = self.settlement_ops.get_pending_settlements(group_id)
        return [SettlementResponse.model_validate(s, from_attributes=True) for s in settlements]

    # ========================================================================
    # CALCULATE & CREATE
    # ========================================================================

    def calculate_and_persist_settlements(
        self,
        group_id: int,
        caller_id: int,
        subset_users: list[int] | None = None,
    ) -> list[SettlementResponse]:
        self.group_service.validate_user_is_group_member(group_id, caller_id)

        try:
            balance_service = BalanceService(self.db)
            user_balances = balance_service.get_group_balances(group_id)

            if not user_balances:
                return []

            # delete old pending settlements so we don't duplicate
            self.settlement_ops.delete_pending_settlements(group_id)

            payments = CalculationService.calculate_min_cash_flow_for_group(
                group_id=group_id,
                user_balances=user_balances,
                subset_users=subset_users,
            )

            if not payments:
                return []

            settlement_creates = [
                SettlementCreate(
                    group_id=p["group_id"],
                    payer_id=p["payer_id"],
                    receiver_id=p["receiver_id"],
                    amount=p["amount"],
                )
                for p in payments
            ]

            created = self.settlement_ops.create_settlements(settlement_creates)
            self.db.commit()

            return [SettlementResponse.model_validate(s, from_attributes=True) for s in created]

        except Exception as e:
            self.db.rollback()
            self.logger.exception("Failed to calculate and persist settlements")
            raise DatabaseOperationException("Failed to create settlements") from e

    # ========================================================================
    # UPDATE
    # ========================================================================

    def mark_settlement_paid(self, settlement_id: int, caller_id: int) -> SettlementResponse:
        """
        Mark settlement paid AND apply the payment to balances so group balances update.
        """
        try:
            settlement = self.settlement_ops.get_settlement_by_id(settlement_id)

            if not settlement:
                raise EntityNotFound("Settlement", {"id": settlement_id})

            # Security: caller must be member of the group
            self.group_service.validate_user_is_group_member(settlement.group_id, caller_id)

            # --- APPLY BALANCE CHANGES ---
            # debtor (payer_id) pays -> debtor moves toward 0  => +amount
            # creditor (receiver_id) receives -> creditor moves toward 0 => -amount
            balance_service = BalanceService(self.db)
            amount: Decimal = Decimal(str(settlement.amount))

            balance_service.add_to_balance(
                group_id=settlement.group_id,
                user_id=settlement.payer_id,
                amount=amount,
            )

            balance_service.subtract_from_balance(
                group_id=settlement.group_id,
                user_id=settlement.receiver_id,
                amount=amount,
            )

            # Mark settlement paid
            updated = self.settlement_ops.mark_settlement_paid(settlement_id)

            self.db.commit()

            return SettlementResponse.model_validate(updated, from_attributes=True)

        except EntityNotFound:
            raise
        except Exception as e:
            self.db.rollback()
            self.logger.exception("Failed to mark settlement as paid")
            raise DatabaseOperationException("Failed to mark settlement as paid") from e
