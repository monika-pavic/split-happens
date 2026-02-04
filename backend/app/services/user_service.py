from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from auth.password_handler import BcryptPasswordHasher
from models.user_model import (
    UserResponse,
    UserCreate,
    UserUpdate,
    UserCreateInternal,
    UserUpdateInternal,
)
from exceptions import (
    UserNotFoundException,
    DatabaseOperationException,
    UserAlreadyExistsException,
)


class UserService:
    def __init__(
        self,
        db: Session,
        user_operations=UserOperations,
        password_hasher=None,
    ):
        self.db = db
        self.user_operations = user_operations
        self.password_hasher = password_hasher or BcryptPasswordHasher()

    def get_all_users(self) -> list[UserResponse]:
        return self.user_operations.get_all_users(self.db)

    def get_user_by_id(self, user_id: int) -> UserResponse:
        user = self.user_operations.get_user_by_id(self.db, user_id)
        if not user:
            raise UserNotFoundException(f"User with id {user_id} not found")
        return user

    def create_new_user(self, user_data: UserCreate) -> UserResponse:
        try:
            existing_user = self.user_operations.get_user_internal_by_email(
                self.db, str(user_data.email)
            )
            if existing_user:
                raise UserAlreadyExistsException("User with that email already exists")

            user_create_internal = UserCreateInternal(
                username=user_data.username,
                email=user_data.email,
                password_hash=self.password_hasher.hash_password(user_data.password),
                firstname=user_data.firstname,
                lastname=user_data.lastname,
            )

            return self.user_operations.create_new_user(self.db, user_create_internal)

        except UserAlreadyExistsException as e:
            raise e

        except DatabaseOperationException as e:
            raise DatabaseOperationException("Database operation failed") from e

        except Exception as e:
            raise DatabaseOperationException("Failed to create user") from e

    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        user_update_internal = UserUpdateInternal(
            email=user_data.email,
            firstname=user_data.firstname,
            lastname=user_data.lastname,
            password_hash=(
                self.password_hasher.hash_password(user_data.password)
                if user_data.password is not None
                else None
            ),
        )
        updated_user = self.user_operations.update_user(
            self.db, user_id, user_update_internal
        )
        if not updated_user:
            raise UserNotFoundException(f"User with id {user_id} not found")

        return updated_user

    def delete_user(self, user_id: int) -> None:
        deleted: bool = self.user_operations.delete_user(self.db, user_id)

        if not deleted:
            raise UserNotFoundException(f"User with id {user_id} not found")
