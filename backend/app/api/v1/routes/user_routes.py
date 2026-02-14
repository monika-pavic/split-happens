import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db_session
from app.models import UserCreate, UserResponse, UserUpdate
from app.auth.jwt_bearer import validate_jwt_user
from app.services.user_service import UserService
from app.exceptions import (
    DatabaseOperationException,
    FailedToGetUsersException,
    UserAlreadyExistsException,
    UserNotFoundException,
)

router = APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[Depends(validate_jwt_user)],
)

logger = logging.getLogger("api.v1.users")


# ============================================================================
# GET Endpoints
# ============================================================================


@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db_session)) -> list[UserResponse]:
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
    user_id: int = Depends(validate_jwt_user),
) -> UserResponse:
    service = UserService(db, logger=logger)
    try:
        return service.get_user_by_id(user_id)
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
) -> UserResponse:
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
# POST Endpoints
# ============================================================================


@router.post("/", response_model=UserResponse, status_code=201)
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db_session),
) -> UserResponse:
    service = UserService(db, logger=logger)
    try:
        return service.create_new_user(user_data)

    except UserAlreadyExistsException as e:
        logger.warning("User already exists: %s", e)
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists",
        ) from e
    except DatabaseOperationException as e:
        logger.exception("Database error creating user")
        raise HTTPException(status_code=500, detail="Failed to create user") from e
    except Exception as e:
        logger.exception("Unhandled error creating user")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


# ============================================================================
# PATCH Endpoints
# ============================================================================


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db_session),
) -> UserResponse:
    service = UserService(db, logger=logger)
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
) -> None:
    service = UserService(db, logger=logger)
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