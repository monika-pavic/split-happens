from pydantic import BaseModel

class BearerToken(BaseModel):
    """JWT Bearer token response sent to authenticated clients.
    
    access_token: JWT token string for Authorization header
    refresh_token: JWT refresh token string for refreshing access tokens
    token_type: Always 'bearer' for standard JWT authentication
    """
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int

class AccessToken(BaseModel):
    """JWT access token without refresh token. Only send when token got refreshed."""
    access_token: str
    token_type: str
    expires_in: int

class TokenPayload(BaseModel):
    """JWT token payload extracted from decoded JWT.
    
    sub: User ID (subject claim)
    exp: Token expiration timestamp (Unix epoch)
    role: User's role (admin, system_admin, user)
    email: User email address
    """
    sub: str
    exp: int
    iat: int
    role: str
    email: str

class TokenData(BaseModel):
    """Extracted and validated token data used internally.
    
    user_id: Authenticated user's ID
    role: User's role defaulting to UserRole.User if token has no role claim
    """
    user_id: int
    role: str
    email: str