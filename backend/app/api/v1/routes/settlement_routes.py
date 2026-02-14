from __future__ import annotations

import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db_session
from app.db.operations.settlement_operations import SettlementOperations
from app.db.operations.group_operations import GroupOperations
from app.models.settlement_model import (
    SettlementCreate,
    SettlementResponse,
    SettlementDetailResponse,
    SettlementListItem,
)
from app.services.calculation_service import CalculationService
from app.services.balance_service import BalanceService
from app.auth.jwt_bearer import validate_jwt_user
from app.exceptions import DatabaseOperationException, EntityNotFound

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/settlements", tags=["settlements"])


# ============================================================================
# GET Endpoints
# ============================================================================


@router.get("/group/{group_id}", response_model=list[SettlementListItem])
def get_group_settlements(
    group_id: int,
    db: Session = Depends(get_db_session),
    _current_user_id: int = Depends(validate_jwt_user),
) -> list[SettlementListItem]:
    """Get all settlements for a group."""
    try:
        settlement_ops = SettlementOperations(db, logger=logger)
        settlements = settlement_ops.get_settlements_for_group(group_id)
        return [
            SettlementListItem.model_validate(s, from_attributes=True)
            for s in settlements
        ]
    except Exception as e:
        logger.exception("Failed to fetch settlements")
        raise HTTPException(status_code=500, detail="Failed to fetch settlements") from e


@router.get("/group/{group_id}/pending", response_model=list[SettlementListItem])
def get_pending_settlements(
    group_id: int,
    db: Session = Depends(get_db_session),
    _current_user_id: int = Depends(validate_jwt_user),
) -> list[SettlementListItem]:
    """Get all unpaid settlements for a group."""
    try:
        settlement_ops = SettlementOperations(db, logger=logger)
        settlements = settlement_ops.get_pending_settlements(group_id)
        return [
            SettlementListItem.model_validate(s, from_attributes=True)
            for s in settlements
        ]
    except Exception as e:
        logger.exception("Failed to fetch pending settlements")
        raise HTTPException(
            status_code=500, detail="Failed to fetch pending settlements"
        ) from e


@router.get("/{settlement_id}", response_model=SettlementDetailResponse)
def get_settlement_detail(
    settlement_id: int,
    db: Session = Depends(get_db_session),
    _current_user_id: int = Depends(validate_jwt_user),
) -> SettlementDetailResponse:
    """Get detailed settlement information with user and group references."""
    try:
        settlement_ops = SettlementOperations(db, logger=logger)
        settlement = settlement_ops.get_settlement_by_id(settlement_id)
        return SettlementDetailResponse.model_validate(settlement, from_attributes=True)
    except EntityNotFound as e:
        logger.warning(f"Settlement not found: {e}")
        raise HTTPException(status_code=404, detail="Settlement not found") from e
    except Exception as e:
        logger.exception("Failed to fetch settlement")
        raise HTTPException(status_code=500, detail="Failed to fetch settlement") from e


# ============================================================================
# POST Endpoints
# ============================================================================


@router.post("/group/{group_id}/calculate", response_model=list[SettlementResponse])
def calculate_and_create_settlements(
    group_id: int,
    subset_users: list[int] | None = None,
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user),  # Requires JWT Bearer token (validated, but not role-checked)
) -> list[SettlementResponse]:
    """
    Calculate minimal settlements for a group and persist them.

    Business Logic:
    - Fetches all current balances for group members
    - Uses CalculationService to compute minimal payment transfers
    - Persists settlements to DB and resets balances (not shown in this endpoint)

    Query Parameters:
    - subset_users: Optional list of user_ids to include in settlement (if None, uses all members)

    Returns:
        List of created Settlement objects (persisted to DB)
        Returns 400 if group has no balances (nothing to settle)
    """
    try:
        # Get group and verify it exists
        group_ops = GroupOperations(db, logger=logger)
        group = group_ops.get_group_by_id(group_id)
        if not group:
            raise HTTPException(status_code=404, detail="Group not found")

        # Get current balances for group
        balance_service = BalanceService(db)
        user_balances = balance_service.get_group_balances(group_id)

        if not user_balances:
            raise HTTPException(status_code=400, detail="No balances to settle")

        # Calculate minimal settlements
        payments = CalculationService.calculate_min_cash_flow_for_group(
            group_id=group_id,
            user_balances=user_balances,
            subset_users=subset_users,
        )

        if not payments:
            return []

        # Persist settlements to database
        settlement_ops = SettlementOperations(db, logger=logger)

        settlement_creates = [
            SettlementCreate(
                group_id=p["group_id"],
                payer_id=p["payer_id"],
                receiver_id=p["receiver_id"],
                amount=p["amount"],
            )
            for p in payments
        ]

        created_settlements = settlement_ops.create_settlements(settlement_creates)
        db.commit()

        logger.info(f"Created {len(created_settlements)} settlements for group {group_id}")

        return [
            SettlementResponse.model_validate(s, from_attributes=True)
            for s in created_settlements
        ]

    except HTTPException:
        raise
    except DatabaseOperationException as e:
        logger.exception("Database error during settlement calculation")
        raise HTTPException(status_code=500, detail="Failed to create settlements") from e
    except Exception as e:
        logger.exception("Unexpected error during settlement calculation")
        raise HTTPException(status_code=500, detail="Internal server error") from e


# ============================================================================
# PATCH Endpoints
# ============================================================================


@router.patch("/{settlement_id}/mark-paid", response_model=SettlementResponse)
def mark_settlement_paid(
    settlement_id: int,
    db: Session = Depends(get_db_session),
    _current_user_id: int = Depends(validate_jwt_user),
) -> SettlementResponse:
    """Mark a settlement as paid."""
    try:
        settlement_ops = SettlementOperations(db, logger=logger)
        settlement = settlement_ops.mark_settlement_paid(settlement_id)
        db.commit()
        logger.info(f"Marked settlement {settlement_id} as paid")
        return SettlementResponse.model_validate(settlement, from_attributes=True)
    except EntityNotFound as e:
        logger.warning(f"Settlement not found: {e}")
        raise HTTPException(status_code=404, detail="Settlement not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error marking settlement as paid")
        raise HTTPException(
            status_code=500, detail="Failed to mark settlement as paid"
        ) from e
    except Exception as e:
        logger.exception("Unexpected error marking settlement as paid")
        raise HTTPException(status_code=500, detail="Internal server error") from e


# ============================================================================
# DELETE Endpoints
# ============================================================================


@router.delete("/{settlement_id}", status_code=204)
def delete_settlement(
    settlement_id: int,
    db: Session = Depends(get_db_session),
    _current_user_id: int = Depends(validate_jwt_user),
) -> None:
    """Delete a settlement."""
    try:
        settlement_ops = SettlementOperations(db, logger=logger)
        settlement_ops.delete_settlement(settlement_id)
        db.commit()
        logger.info(f"Deleted settlement {settlement_id}")
    except EntityNotFound as e:
        logger.warning(f"Settlement not found: {e}")
        raise HTTPException(status_code=404, detail="Settlement not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error deleting settlement")
        raise HTTPException(status_code=500, detail="Failed to delete settlement") from e
    except Exception as e:
        logger.exception("Unexpected error deleting settlement")
        raise HTTPException(status_code=500, detail="Internal server error") from e
