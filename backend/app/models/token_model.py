from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from custom_types.role_type import UserRole
from core.settings import get_config
cfg = get_config()

class BearerToken(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: str
    iat: int
    exp: int
    iss: str = cfg.JWT_ISSUER
    roles: List[UserRole] = Field(default_factory=lambda: [UserRole.USER])
    email: Optional[EmailStr] = None