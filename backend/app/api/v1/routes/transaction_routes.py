import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db_session
from app.models.custom_types.role_type import UserRole
from app.models import TransactionCreate, TransactionResponse, TransactionUpdate
from app.models.token_model import TokenData
from app.services import TransactionService
from app.auth.jwt_bearer import validate_access_token, validate_access_token_roles
from app.exceptions import (
    DatabaseOperationException,
    EntityNotFound,
    FailedToGetTransactionsException,
    TransactionNotFoundException,
)

router = APIRouter(
    prefix="/transactions",
    tags=["transactions"],
    dependencies=[Depends(validate_access_token)],
)

logger = logging.getLogger("api.v1.transactions")


# ============================================================================
# GET Endpoints
# ============================================================================


@router.get("/", response_model=list[TransactionResponse])
def get_all_transactions(db: Session = Depends(get_db_session), 
                         token_data: TokenData = Depends(validate_access_token_roles(UserRole.Admin))) -> list[TransactionResponse]:
    """Admin endpoint to get all transactions in the system"""
    service = TransactionService(db, logger=logger)
    try:
        transactions = service.get_all_transactions()
    except FailedToGetTransactionsException as e:
        logger.exception("Failed to map transactions")
        raise HTTPException(
            status_code=500, detail="Failed to retrieve transactions"
        ) from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching transactions")
        raise HTTPException(
            status_code=500, detail="Failed to retrieve transactions"
        ) from e
    except Exception as e:
        logger.exception("Unhandled error fetching transactions")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

    if not transactions:
        raise HTTPException(status_code=404, detail="No transactions found")

    return transactions

@router.get("/group/{group_id}", response_model=list[TransactionResponse])
def get_group_transactions(
    group_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> list[TransactionResponse]:
    """Get all transactions for a specific group (member-only)."""
    service = TransactionService(db, logger=logger)
    caller_id = token_data.user_id
    try:
        return service.get_transactions_for_group(group_id, caller_id)
    except EntityNotFound as e:
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail="Failed to fetch transactions") from e
    except Exception as e:
        logger.exception("Unhandled error fetching group transactions")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction_by_id(
    transaction_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token_roles(UserRole.Admin)),
) -> TransactionResponse:
    """Get transaction by ID. Admin endpoint."""
    service = TransactionService(db, logger=logger)
    try:
        return service.get_transaction_by_id(transaction_id)
    except TransactionNotFoundException as e:
        logger.warning("Transaction not found: %s", e)
        raise HTTPException(status_code=404, detail="Transaction not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching transaction")
        raise HTTPException(
            status_code=500, detail="Failed to retrieve transaction"
        ) from e
    except Exception as e:
        logger.exception("Unhandled error fetching transaction")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# POST Endpoints
# ============================================================================


@router.post("/create", response_model=TransactionResponse, status_code=201)
def create_transaction(
    transaction_data: TransactionCreate,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> TransactionResponse:
    """
    Create transaction and automatically calculate debits/balance updates.

    Side Effects:
    - Creates transaction record
    - Creates debit entries for each participant (expense split)
    - Updates group member balances (payer goes negative, debtors go positive)
    - All changes committed atomically via get_db_session dependency

    Returns 404 if referenced group, payer, or category doesn't exist.
    """
    service = TransactionService(db, logger=logger)

    try:
        return service.create_transaction(transaction_data, caller_id=token_data.user_id)

    except FailedToGetTransactionsException as e:
        logger.exception("Failed to map created transaction")
        raise HTTPException(status_code=500, detail="Failed to create transaction") from e

    except EntityNotFound as e:
        logger.warning("Referenced entity not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e

    except DatabaseOperationException as e:
        logger.exception("Database error creating transaction")
        raise HTTPException(status_code=500, detail="Failed to create transaction") from e

    except Exception as e:
        logger.exception("Unhandled error creating transaction")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# PATCH Endpoints
# ============================================================================


@router.patch("/{transaction_id}", response_model=TransactionResponse)
def update_transaction(
    transaction_id: int,
    transaction_data: TransactionUpdate,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> TransactionResponse:
    service = TransactionService(db, logger=logger)
    try:
        return service.update_transaction(transaction_id, transaction_data, caller_id=token_data.user_id)
    except TransactionNotFoundException as e:
        logger.warning("Transaction not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e

    except FailedToGetTransactionsException as e:
        logger.exception("Failed to map updated transaction")
        raise HTTPException(status_code=500, detail="Failed to update transaction") from e

    except DatabaseOperationException as e:
        logger.exception("Database error updating transaction")
        raise HTTPException(status_code=500, detail="Failed to update transaction") from e

    except Exception as e:
        logger.exception("Unhandled error updating transaction")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# DELETE Endpoints
# ============================================================================


@router.delete("/{transaction_id}", status_code=204)
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> None:
    service = TransactionService(db, logger=logger)

    try:
        service.delete_transaction(transaction_id, caller_id=token_data.user_id)

    except TransactionNotFoundException as e:
        logger.warning("Transaction not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e

    except DatabaseOperationException as e:
        logger.exception("Database error deleting transaction")
        raise HTTPException(status_code=500, detail="Failed to delete transaction") from e

    except Exception as e:
        logger.exception("Unhandled error deleting transaction")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e
