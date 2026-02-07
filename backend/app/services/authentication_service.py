import logging
from logging import Logger

import bcrypt
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from db.schemas.users import User
from exceptions import UserNotFoundException, InvalidCredentials
from datetime import timedelta
from auth.jwt_handler import create_access_token
from core.settings import get_config
from models.token_model import BearerToken


class AuthenticationService:
    def __init__(
        self,
        db: Session,
        users: UserOperations | None = None,
        logger: Logger | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.users = users or UserOperations(db, logger=self.logger)
        self.cfg = get_config()

    def __is_valid_user_password(self, form_password: str, db_password_hash: str) -> bool:
        return bcrypt.checkpw(form_password.encode('utf-8'), db_password_hash.encode('utf-8'))

    def authenticate_user(self, form_data: OAuth2PasswordRequestForm) -> BearerToken:
        # Check if user exists
        user: User | None = self.users.get_user_by_email(form_data.username)
        if not user:
                raise UserNotFoundException("User does not exist")

        # form_data.username is the email address of the user to login
        if not self.__is_valid_user_password(form_data.password, str(user.password)):
            raise InvalidCredentials("User is unauthenticated")

        else:
            access_token_expires = timedelta(minutes=self.cfg.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
            access_token = create_access_token(
                subject=str(user.id),
                # ROLE HARDCODED as not implemented in database yet
                roles=["user"],
                expires_delta=access_token_expires
                
            )
            return BearerToken(
                access_token=access_token,
                token_type="bearer"
            )
