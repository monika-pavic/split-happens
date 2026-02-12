import logging
from logging import Logger
from datetime import timedelta

import bcrypt
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.db.operations.user_operation import UserOperations
from app.db.schemas.users import User
from app.exceptions import UserNotFoundException, InvalidCredentials
from app.auth.jwt_handler import create_access_token
from app.core.settings import get_config
from app.models.token_model import BearerToken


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

        # Generate JWT token with configured expiry
        access_token_expires = timedelta(minutes=self.cfg.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            subject=str(user.id),
            roles=["user"],  # TODO: implement role-based access control from database
            expires_delta=access_token_expires
        )

        return BearerToken(
            access_token=access_token,
            token_type="bearer"
        )
