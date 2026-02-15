import logging
from logging import Logger

import bcrypt
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.models.custom_types.role_type import UserRole
from app.db.operations.user_operation import UserOperations
from app.db.schemas.users import User
from app.exceptions import UserNotFoundException, InvalidCredentials
from app.auth.jwt_handler import create_access_token, create_refresh_token
from app.core.settings import get_config
from app.models.token_model import AccessToken, BearerToken, TokenData


class AuthenticationService:
    """
    Authenticates users and generates JWT tokens.
    - Password verification via bcrypt
    - JWT token generation with configurable expiry
    """

    def __init__(
        self,
        db: Session,
        users: UserOperations | None = None,
        logger: Logger | None = None,
        cfg=None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.users = users or UserOperations(db, logger=self.logger)
        self.cfg = cfg or get_config()


    # ========================================================================
    # Helper Methods
    # ========================================================================

    def __is_valid_user_password(self, form_password: str, db_password_hash: str) -> bool:
        """
        Verify plaintext password against bcrypt hash.
        """
        return bcrypt.checkpw(form_password.encode('utf-8'), db_password_hash.encode('utf-8'))

    # ========================================================================
    # Authentication
    # ========================================================================

    def authenticate_user(self, form_data: OAuth2PasswordRequestForm) -> BearerToken:
        """
        Authenticate user via email and password, return JWT token.
        
        Args:
            form_data: OAuth2 form with username (email) and password
            
        Returns:
            BearerToken with access_token and token_type
            
        Raises:
            UserNotFoundException: User email not found
            InvalidCredentials: Password mismatch
        """
        # Check if user exists by email
        user: User | None = self.users.get_user_by_email(form_data.username)
        if not user:
            raise UserNotFoundException("User does not exist")

        # Verify password matches stored hash
        if not self.__is_valid_user_password(form_data.password, str(user.password)):
            raise InvalidCredentials("User is unauthenticated")

        access_token = create_access_token(
            subject=str(user.id),
            role = UserRole(user.role.name) if user.role else UserRole.USER,
            email=user.email,
        )

        refresh_token = create_refresh_token(
            subject=str(user.id),
            role = UserRole(user.role.name) if user.role else UserRole.USER,
            email=user.email,
        )

        return BearerToken(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=self.cfg.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )

    def refresh_access_token(self, token_data: TokenData) -> AccessToken:
        """
        Refresh access token using a valid refresh token.
        
        Args:
            refresh_token: JWT refresh token string
            
        Returns:
            AccessToken with new access_token and token_type
            
        Raises:
            InvalidCredentials: Refresh token is invalid or expired
        """
        # Refresh token validation is handled by the dependency, so if we are here, the token is valid
        new_access_token = create_access_token(
            subject=str(token_data.user_id),
            role=UserRole(token_data.role),
            email=token_data.email,
        )
        
        return AccessToken(
            access_token=new_access_token,
            token_type="bearer",
            expires_in=self.cfg.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )