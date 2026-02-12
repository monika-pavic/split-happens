from datetime import datetime, timedelta
from typing import Any, Dict, Optional, List
from jose import jwt
from app.core.settings import get_config

cfg = get_config()

def create_access_token(subject: str, roles: List[str], expires_delta: Optional[timedelta] = None) -> str:
    """
    Create JWT access token
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=cfg.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {
        "sub": str(subject),
        "exp": expire,
        "iat": datetime.utcnow(),
        "roles": roles
    }
    encoded_jwt = jwt.encode(
        to_encode, cfg.JWT_SECRET_KEY, algorithm=cfg.JWT_ALGORITHM
    )
    return encoded_jwt


def decode_token(token: str) -> Dict[str, Any]:
    """
    Decode JWT token
    """
    payload = jwt.decode(
        token, cfg.JWT_SECRET_KEY, algorithms=[cfg.JWT_ALGORITHM]
    )
    return payload

