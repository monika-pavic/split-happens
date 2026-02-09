import logging

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
#from auth.jwt_bearer import validate_jwt_user
from db.session import get_db_session
from models import UserResponse, UserCreate, BearerToken
from services import AuthenticationService, UserService
from exceptions import (
    DatabaseOperationException,
    InvalidCredentials,
    UserAlreadyExistsException,
    UserNotFoundException,
)
from typing import Any
router = APIRouter(prefix="/auth")

logger = logging.getLogger("api.v1.auth")


@router.post("/login", response_model=BearerToken)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db_session)) -> Any:
    """
    OAuth2 compatible token login, returns an access token
    """
    service = AuthenticationService(db, logger=logger)
    try:

        return service.authenticate_user(form_data)


    except (InvalidCredentials, UserNotFoundException) as e:
        logger.warning("Login failed: %s", e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        ) from e
    except DatabaseOperationException as e:
        logger.exception("Database error during login")
        raise HTTPException(status_code=500, detail="Failed to login") from e
    except Exception as e:
        logger.exception("Unhandled error during login")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

@router.post("/register", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db_session)):
    service = UserService(db, logger=logger)
    try:
        return service.create_new_user(user_data)
    
    except UserAlreadyExistsException as e:
        logger.warning("User already exists")
        raise HTTPException(status_code=409, detail="User with this email already exists") from e
    except DatabaseOperationException as e:
        logger.exception("Database error during registration")
        raise HTTPException(status_code=500, detail="Failed to register user") from e
    except Exception as e:
        logger.exception("Unhandled error during registration")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

