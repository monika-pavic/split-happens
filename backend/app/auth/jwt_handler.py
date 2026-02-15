from datetime import datetime, timedelta, timezone
from collections.abc import MutableMapping
from typing import Any, Dict
from jose import jwt, JWTError, ExpiredSignatureError
from app.models.token_model import TokenPayload
from app.models.custom_types import UserRole
from app.core.settings import get_config

cfg = get_config()

def create_access_token(subject: str, role: UserRole, email: str) -> str:
    """
    Create JWT access token
    """

    expire = datetime.now(timezone.utc) + timedelta(minutes=cfg.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode = TokenPayload(
        sub=str(subject),
        exp=int(expire.timestamp()),
        iat=int(datetime.now(timezone.utc).timestamp()),
        email=str(email),
        role=str(role.value),
    ).model_dump()

    encoded_jwt = jwt.encode(
        to_encode, cfg.JWT_SECRET_KEY, algorithm=cfg.JWT_ALGORITHM
    )
    return encoded_jwt



def create_refresh_token(subject: str, role: UserRole, email: str) -> str:
    """
    Create JWT refresh token
    """
    expire = datetime.now(timezone.utc) + timedelta(minutes=cfg.JWT_REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60)
    
    to_encode: MutableMapping[str, Any] = TokenPayload(
        sub=str(subject),
        exp=int(expire.timestamp()),
        iat=int(datetime.now(timezone.utc).timestamp()),
        email=str(email),
        role=str(role.value),
    ).model_dump()
    
    encoded_jwt = jwt.encode(
        to_encode, cfg.JWT_SECRET_KEY, algorithm=cfg.JWT_ALGORITHM
    )
    
    return encoded_jwt


def decode_token(token: str) -> Dict[str, Any]:
    """
    Decode JWT token and return payload as dictionary. Raises JWTError if token is invalid or expired.
    """
    try:
        return jwt.decode(token, cfg.JWT_SECRET_KEY, algorithms=[cfg.JWT_ALGORITHM])
    except ExpiredSignatureError:
        raise ExpiredSignatureError("Token has expired")
    except JWTError:
        raise JWTError("Invalid token")
    except Exception as e:
        raise JWTError(f"Token decoding error: {str(e)}")


