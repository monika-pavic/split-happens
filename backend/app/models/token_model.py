from pydantic import BaseModel, Field
from typing import Optional, List

# Public DTOs

class BearerToken(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: Optional[str] = None
    exp: Optional[int] = None
    roles: List[str] = Field(default_factory=list)
    email: Optional[str] = None

class TokenData(BaseModel):
    user_id: Optional[str] = None
    roles: List[str] = Field(default_factory=lambda: ["user"])


#######################################

# Internal Token Models


class InternalTokenPayload(TokenPayload):
    pass


class InternalTokenData(TokenData):
    pass