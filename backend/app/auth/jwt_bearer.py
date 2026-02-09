from datetime import datetime
import logging
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from pydantic import ValidationError
from typing import Optional, List, Callable
from models.token_model import TokenPayload
from core.settings import get_config
from auth.jwt_handler import decode_token

cfg = get_config()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{cfg.API_VERSION_PATH}/auth/login")

logger = logging.getLogger("api.auth.jwt")


def validate_jwt_user(token: str = Depends(oauth2_scheme)) -> int:
    """
    Validates token and returns the username
    """
    try:
        payload = decode_token(token)
        # **payload unpacks the dictionary arguments
        token_data = TokenPayload(**payload)
<<<<<<< HEAD
        if token_data.exp is None or token_data.sub is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Could not validate credentials",
=======
        if token_data.exp is None:
            logger.warning("Token missing expiration")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing expiration",
>>>>>>> dev
                headers={"WWW-Authenticate": "Bearer"},
            )
        # Check token expiration
        if datetime.fromtimestamp(token_data.exp) < datetime.now():
            logger.warning("Token expired")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token expired",
                headers={"WWW-Authenticate": "Bearer"},
            )
        if token_data.sub is None:
            logger.warning("Token missing subject")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing subject",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return int(token_data.sub)
    except (JWTError, ValidationError):
<<<<<<< HEAD
=======
        logger.warning("Could not validate credentials")
>>>>>>> dev
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


def validate_jwt_user_roles(
    required_roles: Optional[List[str]] = None
<<<<<<< HEAD
) -> Callable[[str], str]:
=======
) -> Callable[..., str]:
>>>>>>> dev
    """
    Creates a dependency that checks if the current user has the required roles
    """
    if required_roles is None:
        required_roles = []
    def _inner(token: str = Depends(oauth2_scheme)) -> str:
        try:
            payload = decode_token(token)
            token_data = TokenPayload(**payload)
<<<<<<< HEAD
            if token_data.exp is None or token_data.sub is None:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Could not validate credentials",
=======
            if token_data.exp is None:
                logger.warning("Token missing expiration")
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Token missing expiration",
>>>>>>> dev
                    headers={"WWW-Authenticate": "Bearer"},
                )
            # Check token expiration
            if datetime.fromtimestamp(token_data.exp) < datetime.now():
                logger.warning("Token expired")
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Token expired",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            if token_data.sub is None:
                logger.warning("Token missing subject")
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Token missing subject",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            # If no specific roles required, just authentication is enough
            if not required_roles:
                return token_data.sub
            # Check if user has at least one of the required roles
            user_roles = set(token_data.roles)
            if not any(role in user_roles for role in required_roles) and "admin" not in user_roles:
                logger.warning("Insufficient permissions")
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Insufficient permissions",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            return token_data.sub
        except (JWTError, ValidationError):
            logger.warning("Could not validate credentials")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
    return _inner