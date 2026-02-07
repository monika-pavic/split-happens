from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from exceptions import UserNotFoundException, InvalidCredentials
from datetime import timedelta
from auth.jwt_handler import create_access_token
from auth.password_handler import BcryptPasswordHasher
from core.settings import get_config
from models.token_model import BearerToken
from models.user_model import InternalUser


class AuthenticationService:
    def __init__(
        self,
        db: Session,
        user_operations=UserOperations,
        password_hasher=None,
    ):
        self.db = db
        self.user_operations = user_operations
        self.password_hasher = password_hasher or BcryptPasswordHasher()
        self.cfg = get_config()

    def authenticate_user(self, form_data: OAuth2PasswordRequestForm) -> BearerToken:
        # Check if user exists
        try:
            user: InternalUser | None = self.user_operations.get_user_by_email(
                self.db, form_data.username
            )
        except Exception as e:
            raise UserNotFoundException("Failed to retrieve user") from e
        if not user:
            # Do not leak whether the user exists.
            raise InvalidCredentials("Incorrect email or password")

        # form_data.username is the email address of the user to login
        if not self.password_hasher.verify_password(form_data.password, str(user.password_hash)):
            raise InvalidCredentials("Incorrect email or password")

        else:
            access_token_expires = timedelta(minutes=self.cfg.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
            access_token = create_access_token(
                subject=str(user.id),
                roles=[user.role_id.name.lower()],
                expires_delta=access_token_expires
                
            )
            return BearerToken(
                access_token=access_token,
                token_type="bearer"
            )
