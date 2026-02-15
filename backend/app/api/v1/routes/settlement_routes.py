from __future__ import annotations

import logging
import traceback

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from models.settlement_model import (
    SettlementResponse,
    SettlementDetailResponse,
    SettlementListItem,
)
from models.token_model import TokenData
from models.balance_model import BalanceResponse
from services.balance_service import BalanceService
from services.settlement_service import SettlementService
from auth.jwt_bearer import validate_access_token
from exceptions import DatabaseOperationException, EntityNotFound
from db.session import get_db_session

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/settlements", tags=["settlements"])


# ============================================================================
# GET ALL SETTLEMENTS
# ============================================================================

@router.get("/group/{group_id}", response_model=list[SettlementListItem])
def get_group_settlements(
    group_id: int,
    caller_id: int ,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
):

    service = SettlementService(db, logger=logger)
    caller_id = token_data.user_id

    try:
        caller_id: int = _token_data.user_id
        settlements = service.get_group_settlements(group_id, caller_id)

        return [
            SettlementListItem.model_validate(s, from_attributes=True)
            for s in settlements
        ]

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# GET PENDING SETTLEMENTS
# ============================================================================

@router.get("/group/{group_id}/pending", response_model=list[SettlementListItem])
def get_pending_settlements(
    group_id: int,
    caller_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
):

    service = SettlementService(db, logger=logger)
    caller_id = token_data.user_id

    try:
        caller_id: int = _token_data.user_id
        settlements = service.get_pending_settlements(group_id, caller_id)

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

        print("DEBUG BALANCE:", balance.amount if balance else None)

        if balance is None:
            raise HTTPException(status_code=404, detail="Balance not found")

        return BalanceResponse.model_validate(balance, from_attributes=True)

    except HTTPException:
        raise
    except Exception as e:
        logger.exception("Failed to fetch user balance")
        raise HTTPException(status_code=500, detail="Failed to fetch user balance") from e






# ============================================================================
# CALCULATE SETTLEMENTS
# ============================================================================

@router.post("/group/{group_id}/calculate", response_model=list[SettlementResponse])
def calculate_and_create_settlements(
    group_id: int,
    caller_id: int,
    subset_users: list[int] | None = None,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
):

    service = SettlementService(db, logger=logger)
    caller_id: int = _token_data.user_id

    try:
        settlements = service.calculate_and_persist_settlements(
            group_id=group_id,
            caller_id=caller_id,
            subset_users=subset_users,
        )

        return settlements

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# GET SETTLEMENT DETAIL
# ============================================================================

@router.get("/{settlement_id}", response_model=SettlementDetailResponse)
def get_settlement_detail(
    settlement_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
):

    service = SettlementService(db, logger=logger)
    caller_id = token_data.user_id

    try:
        settlement = service.get_settlement_detail(
            settlement_id=settlement_id,
            caller_id=caller_id,
        )

        return SettlementDetailResponse.model_validate(
            settlement,
            from_attributes=True,
        )

    except EntityNotFound:
        raise HTTPException(status_code=404, detail="Settlement not found")

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# MARK SETTLEMENT AS PAID
# ============================================================================

@router.patch("/{settlement_id}/mark-paid", response_model=SettlementResponse)
def mark_settlement_paid(
    settlement_id: int,
    caller_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
):

    service = SettlementService(db, logger=logger)
    caller_id = token_data.user_id

    try:
        settlement = service.mark_settlement_paid(
            settlement_id=settlement_id,
            caller_id=caller_id,
        )

        return settlement

    except EntityNotFound:
        raise HTTPException(status_code=404, detail="Settlement not found")

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# GET MY BALANCE
# ============================================================================

@router.get("/groups/{group_id}/my_balance", response_model=BalanceResponse)
def get_my_balance_in_group(
    group_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
):

    service = BalanceService(db, logger=logger)
    caller_id = token_data.user_id

    try:
        balance = service.get_my_balance_in_group(caller_id, group_id)

        if balance is None:
            raise HTTPException(status_code=404, detail="Balance not found")

        return BalanceResponse.model_validate(balance, from_attributes=True)

    except HTTPException:
        raise

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
