import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.custom_types.role_type import UserRole
from app.models.token_model import TokenData
from app.db.session import get_db_session
from app.models import UserResponse, UserUpdate
from app.auth.jwt_bearer import validate_access_token, validate_access_token_roles
from app.services.user_service import UserService
from app.exceptions import (
    DatabaseOperationException,
    FailedToGetUsersException,
    UserNotFoundException,
)

router = APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[Depends(validate_access_token)],
)

logger = logging.getLogger("api.v1.users")


# ============================================================================
# GET Endpoints
# ============================================================================


@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db_session), token_data: TokenData = Depends(validate_access_token_roles(UserRole.Admin))) -> list[UserResponse]:
    """Admin endpoint to get all users in the system"""
    service = UserService(db, logger=logger)
    try:
        users = service.get_all_users()
        if not users:
            raise HTTPException(status_code=404, detail="No users found")
        return users
    except FailedToGetUsersException as e:
        logger.exception("Failed to map users")
        raise HTTPException(status_code=500, detail="Failed to retrieve users") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching users")
        raise HTTPException(status_code=500, detail="Failed to retrieve users") from e
    except Exception as e:
        logger.exception("Unhandled error fetching users")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.get("/me", response_model=UserResponse)
def get_user_me(
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> UserResponse:
    service = UserService(db, logger=logger)
    caller_id: int = token_data.user_id
    try:
        return service.get_user_by_id(caller_id)
    except UserNotFoundException as e:
        logger.warning("User not found: %s", e)
        raise HTTPException(status_code=404, detail="User not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching current user")
        raise HTTPException(status_code=500, detail="Failed to retrieve user") from e
    except Exception as e:
        logger.exception("Unhandled error fetching current user")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token_roles(UserRole.Admin)),
) -> UserResponse:
    """Get user by ID. Admin endpoint."""
    service = UserService(db, logger=logger)

    try:
        return service.get_user_by_id(user_id)
    except UserNotFoundException as e:
        logger.warning("User not found: %s", e)
        raise HTTPException(status_code=404, detail="User not found") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching user")
        raise HTTPException(status_code=500, detail="Failed to retrieve user") from e
    except Exception as e:
        logger.exception("Unhandled error fetching user")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# PATCH Endpoints
# ============================================================================


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> UserResponse:
    """Either admin or user himself can update user data. Admin can update any user, regular users can only update their own data."""
    service = UserService(db, logger=logger)
    caller_id: int = token_data.user_id
    if UserRole(token_data.role) != UserRole.Admin and caller_id != user_id:
        logger.warning("Unauthorized update attempt by user_id=%s on user_id=%s", caller_id, user_id)
        raise HTTPException(status_code=403, detail="Not authorized to update this user")
    try:
        return service.update_user(user_id, user_data)

    except UserNotFoundException as e:
        logger.warning("User not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error updating user")
        raise HTTPException(status_code=500, detail="Failed to update user") from e
    except Exception as e:
        logger.exception("Unhandled error updating user")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# DELETE Endpoints
# ============================================================================


@router.delete("/{user_id}", status_code=204)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db_session),
    token_data: TokenData = Depends(validate_access_token),
) -> None:
    service = UserService(db, logger=logger)
    caller_id: int = token_data.user_id
    logger.info("Attempting to delete user_id=%s by caller_id=%s with role=%s", user_id, caller_id, token_data.role)
    if UserRole(token_data.role) != UserRole.Admin and caller_id != user_id:
        logger.warning("Unauthorized delete attempt by user_id=%s on user_id=%s", caller_id, user_id)
        raise HTTPException(status_code=403, detail="Not authorized to delete this user")
    try:
        service.delete_user(user_id)
    except UserNotFoundException as e:
        logger.warning("User not found: %s", e)
        raise HTTPException(status_code=404, detail=str(e)) from e
    except DatabaseOperationException as e:
        logger.exception("Database error deleting user")
        raise HTTPException(status_code=500, detail="Failed to delete user") from e
    except Exception as e:
        logger.exception("Unhandled error deleting user")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e