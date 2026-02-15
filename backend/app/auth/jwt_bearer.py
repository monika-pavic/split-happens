from datetime import datetime, timezone
import logging
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from pydantic import ValidationError
from typing import Callable
from app.models.custom_types import UserRole
from app.models.token_model import TokenPayload, TokenData
from app.core.settings import get_config
from app.auth.jwt_handler import decode_token

cfg = get_config()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{cfg.API_VERSION_PATH}/auth/login")

logger = logging.getLogger("api.auth.jwt")


def __validate_token(token: str) -> TokenData:
    """
    Only validates the token and returns the decoded payload as TokenData.
    """
    try:
        payload = decode_token(token)
        token_data = TokenPayload(**payload)
        if token_data.exp is None:
            logger.warning("Token missing expiration")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing expiration",
                headers={"WWW-Authenticate": "Bearer"},
            )
        # Check token expiration
        if datetime.fromtimestamp(token_data.exp, tz=timezone.utc) < datetime.now(timezone.utc):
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
        return TokenData(user_id=int(token_data.sub), role=token_data.role, email=token_data.email)
    except (JWTError, ValidationError) as e:
        logger.warning("Could not validate credentials: %s", e)
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        ) from e


def validate_access_token(token: str = Depends(oauth2_scheme)) -> TokenData:
    """
    Validates token and returns the username and role from the token payload.
    Raises HTTPException if token is invalid or expired.
    """
    return __validate_token(token)


def validate_refresh_token(token: str = Depends(oauth2_scheme)) -> TokenData:
    """Validates a refresh token and returns the username and role from the token payload."""
    return __validate_token(token)


def validate_access_token_roles(
    required_role: UserRole
) -> Callable[..., TokenData]:
    """
    Creates a dependency that checks if the current user has the required role
    """
    def _inner(token: str = Depends(oauth2_scheme)) -> TokenData:
        token_data = __validate_token(token)
        if token_data.role != required_role.value:
            logger.warning("User role '%s' does not have access to this resource (required: '%s')", token_data.role, required_role.value)
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return token_data

    return _inner


