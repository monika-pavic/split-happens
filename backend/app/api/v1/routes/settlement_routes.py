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
from app.models.token_model import TokenData
from app.models.balance_model import BalanceResponse
from app.services.balance_service import BalanceService
from app.services.settlement_service import SettlementService
from app.auth.jwt_bearer import validate_access_token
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
    _token_data: TokenData = Depends(validate_access_token),
) -> list[SettlementListItem]:
    """Get all settlements for a group."""
    service = SettlementService(db, logger=logger)
    try:
        settlements = service.get_group_settlements(group_id)
        return [
            SettlementListItem.model_validate(s, from_attributes=True)
            for s in settlements
        ]
    except Exception as e:
        logger.exception("Failed to fetch settlements")
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch settlements",
        ) from e


@router.get("/group/{group_id}/pending", response_model=list[SettlementListItem])
def get_pending_settlements(
    group_id: int,
    db: Session = Depends(get_db_session),
    _token_data: TokenData = Depends(validate_access_token),
) -> list[SettlementListItem]:
    """Get all unpaid settlements for a group."""
    service = SettlementService(db, logger=logger)
    try:
        settlements = service.get_pending_settlements(group_id)
        return [
            SettlementListItem.model_validate(s, from_attributes=True)
            for s in settlements
        ]
    except Exception as e:
        logger.exception("Failed to fetch pending settlements")
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch pending settlements",
        ) from e


@router.get("/{settlement_id}", response_model=SettlementDetailResponse)
def get_settlement_detail(
    settlement_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> SettlementDetailResponse:
    """Get detailed settlement information with user and group references."""
    service = SettlementService(db, logger=logger)
    try:
        caller_id: int = token_data.user_id
        settlement = service.get_settlement_detail(settlement_id, caller_id=caller_id)
        return SettlementDetailResponse.model_validate(
            settlement, from_attributes=True
        )
    except EntityNotFound as e:
        logger.warning(f"Settlement not found: {e}")
        raise HTTPException(status_code=404, detail="Settlement not found") from e
    except Exception as e:
        logger.exception("Failed to fetch settlement")
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch settlement",
        ) from e


@router.get("/groups/{group_id}/my_balance", response_model=BalanceResponse)
def get_my_balance_in_group(
    group_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> BalanceResponse:
    """Get the current user's balance in a specific group."""
    service = BalanceService(db, logger=logger)
    caller_id: int = token_data.user_id
    try:
        balance = service.get_my_balance_in_group(caller_id, group_id)
        if balance is None:
            raise HTTPException(status_code=404, detail="Balance not found")
        return BalanceResponse.model_validate(balance, from_attributes=True)
    except HTTPException:
        raise
    except Exception as e:
        logger.exception("Failed to fetch user balance")
        raise HTTPException(status_code=500, detail="Failed to fetch user balance") from e



# ============================================================================
# POST Endpoints
# ============================================================================


@router.post("/group/{group_id}/calculate", response_model=list[SettlementResponse])
def calculate_and_create_settlements(
    group_id: int,
    subset_users: list[int] | None = None,
    db: Session = Depends(get_db_session),
    _token_data: TokenData = Depends(validate_access_token),
) -> list[SettlementResponse]:
    """
    Calculate minimal settlements for a group and persist them.

    Business Logic:
    - Fetches all current balances for group members
    - Uses CalculationService to compute minimal payment transfers
    - Persists settlements to DB

    Query Parameters:
    - subset_users: Optional list of user_ids to include in settlement (if None, uses all members)

    Returns:
        List of created Settlement objects (persisted to DB)
        Returns 400 if group has no balances (nothing to settle)
    """
    service = SettlementService(db, logger=logger)
    try:
        settlements = service.calculate_and_persist_settlements(
            group_id=group_id,
            subset_users=subset_users,
        )
        db.commit()
        return settlements

    except DatabaseOperationException as e:
        logger.exception("Database error during settlement calculation")
        raise HTTPException(
            status_code=500,
            detail="Failed to create settlements",
        ) from e
    except Exception as e:
        logger.exception("Unexpected error during settlement calculation")
        raise HTTPException(
            status_code=500,
            detail="Internal server error",
        ) from e


# ============================================================================
# PATCH Endpoints
# ============================================================================


@router.patch("/{settlement_id}/mark-paid", response_model=SettlementResponse)
def mark_settlement_paid(
    settlement_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> SettlementResponse:
    """Mark a settlement as paid."""
    service = SettlementService(db, logger=logger)
    caller_id: int = token_data.user_id
    try:
        settlement = service.mark_settlement_paid(settlement_id)
        db.commit()
        logger.info(f"Marked settlement {settlement_id} as paid")
        return settlement
    except EntityNotFound as e:
        logger.warning(f"Settlement not found: {e}")
        raise HTTPException(status_code=404, detail="Settlement not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error marking settlement as paid")
        raise HTTPException(
            status_code=500,
            detail="Failed to mark settlement as paid",
        ) from e
    except Exception as e:
        logger.exception("Unexpected error marking settlement as paid")
        raise HTTPException(
            status_code=500,
            detail="Internal server error",
        ) from e


# ============================================================================
# DELETE Endpoints
# ============================================================================


@router.delete("/{settlement_id}", status_code=204)
def delete_settlement(
    settlement_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> None:
    """Delete a settlement."""
    service = SettlementService(db, logger=logger)
    caller_id: int = token_data.user_id
    try:
        service.delete_settlement(settlement_id, caller_id=caller_id)
        db.commit()
        logger.info(f"Deleted settlement {settlement_id}")
    except EntityNotFound as e:
        logger.warning(f"Settlement not found: {e}")
        raise HTTPException(status_code=404, detail="Settlement not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error deleting settlement")
        raise HTTPException(
            status_code=500,
            detail="Failed to delete settlement",
        ) from e
    except Exception as e:
        logger.exception("Unexpected error deleting settlement")
        raise HTTPException(
            status_code=500,
            detail="Internal server error",
        ) from e