from pydantic import BaseModel, Field
from typing import Optional, List

class BearerToken(BaseModel):
    """JWT Bearer token response sent to authenticated clients.
    
    access_token: JWT token string for Authorization header
    token_type: Always 'bearer' for standard JWT authentication
    """
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    """JWT token payload extracted from decoded JWT.
    
    sub: User ID (subject claim)
    exp: Token expiration timestamp (Unix epoch)
    roles: List of user roles encoded in token (admin, system_admin, user)
    email: User email address
    """
    sub: Optional[str] = None
    exp: Optional[int] = None
    roles: List[str] = Field(default_factory=list)
    email: Optional[str] = None

class TokenData(BaseModel):
    """Extracted and validated token data used internally.
    
    user_id: Authenticated user's ID
    roles: User's role list defaulting to ['user'] if token has no roles
    """
    user_id: Optional[str] = None
    roles: List[str] = Field(default_factory=lambda: ["user"])
