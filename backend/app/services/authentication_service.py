import bcrypt
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from exceptions import UserNotFoundException, InvalidCredentials
from datetime import timedelta
from auth.jwt_handler import create_access_token
from core.settings import get_config
from models.token_model import BearerToken
from models.user_model import UserInternal


class AuthenticationService:
    def __init__(self, db: Session, user_operations=UserOperations):
        self.db = db
        self.user_operations = user_operations
        self.cfg = get_config()

    def __is_valid_user_password(self, form_password: str, db_password_hash: str) -> bool:
        return bcrypt.checkpw(form_password.encode('utf-8'), db_password_hash.encode('utf-8'))

    def authenticate_user(self, form_data: OAuth2PasswordRequestForm) -> BearerToken:
        # Check if user exists
        try:
            user: UserInternal | None = self.user_operations.get_user_internal_by_email(self.db, form_data.username)
        except Exception as e:
            raise UserNotFoundException("Failed to retrieve user") from e
        if not user:
                raise UserNotFoundException("User does not exist")

        # form_data.username is the email address of the user to login
        if not self.__is_valid_user_password(form_data.password, str(user.password_hash)):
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
