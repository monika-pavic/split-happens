import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.auth.jwt_bearer import validate_refresh_token
from app.models.token_model import AccessToken
from app.db.session import get_db_session
from app.models import BearerToken, UserCreate, UserResponse, TokenData
from app.services import AuthenticationService, UserService
from app.exceptions import (
    DatabaseOperationException,
    InvalidCredentials,
    UserAlreadyExistsException,
    UserNotFoundException,
)

router = APIRouter(prefix="/auth", tags=["auth"])
logger = logging.getLogger("api.v1.auth")


# ============================================================================
# POST Endpoints
# ============================================================================


@router.post("/login", response_model=BearerToken)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db_session),
) -> Any:
    """
    OAuth2 compatible token login endpoint.
    Expects form data (username, password) in application/x-www-form-urlencoded format.

    Returns BearerToken with access_token and token_type="bearer".

    Error Responses:
    - 401 Unauthorized: invalid credentials + WWW-Authenticate header (OAuth2 standard)
    """
    service = AuthenticationService(db, logger=logger)
    try:
        return service.authenticate_user(form_data)

    except (InvalidCredentials, UserNotFoundException) as e:
        logger.warning("Login failed: %s", e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},  # OAuth2 standard response header
        ) from e
    except DatabaseOperationException as e:
        logger.exception("Database error during login")
        raise HTTPException(status_code=500, detail="Failed to login") from e
    except Exception as e:
        logger.exception("Unhandled error during login")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.post("/register", response_model=UserResponse)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db_session),
) -> UserResponse:
    """
    User registration endpoint.
    Creates new user with hashed password.

    Returns 409 Conflict if email already exists.
    """
    service = UserService(db, logger=logger)
    try:
        return service.create_new_user(user_data)

    except UserAlreadyExistsException as e:
        logger.warning("User already exists")
        raise HTTPException(
            status_code=409, detail="User with this email already exists"
        ) from e
    except DatabaseOperationException as e:
        logger.exception("Database error during registration")
        raise HTTPException(status_code=500, detail="Failed to register user") from e
    except Exception as e:
        logger.exception("Unhandled error during registration")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e


@router.post("/refresh", response_model=AccessToken)
def refresh_access_token(
    token_data: TokenData = Depends(validate_refresh_token),
    db: Session = Depends(get_db_session),
) -> AccessToken:
    """
    Refresh access token using valid refresh token.
    Expects valid refresh token in Authorization header (Bearer <token>).

    Returns new AccessToken with access_token and token_type="bearer".

    Error Responses:
    - 401 Unauthorized: invalid or expired refresh token + WWW-Authenticate header (OAuth2 standard)
    """
    service = AuthenticationService(db, logger=logger)
    try:
        return service.refresh_access_token(token_data)

    except Exception as e:
        logger.exception("Unhandled error during token refresh")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e