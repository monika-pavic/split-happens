from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from auth.password_handler import BcryptPasswordHasher
from models.user_model import (
    UserResponse,
    UserCreate,
    UserUpdate,
    InternalUser,
    InternalUserCreate,
    InternalUserUpdate,
)
from models.custom_types import to_public_user_role
from exceptions import (
    UserNotFoundException,
    DatabaseOperationException,
    UserAlreadyExistsException,
    InvalidPasswordException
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


    def _to_internal_create(self, user_data: UserCreate) -> InternalUserCreate:
        return InternalUserCreate(
            username=user_data.username,
            email=user_data.email,
            password_hash=self.password_hasher.hash_password(user_data.password),
            firstname=user_data.firstname,
            lastname=user_data.lastname,
        )

    def _to_internal_update(self, user_data: UserUpdate) -> InternalUserUpdate:
        return InternalUserUpdate(
            email=user_data.email,
            firstname=user_data.firstname,
            lastname=user_data.lastname,
            password_hash=(
                self.password_hasher.hash_password(user_data.password)
                if user_data.password is not None
                else None
            ),
        )

    def _internal_to_response(self, internal_user: InternalUser) -> UserResponse:
        return UserResponse(
            id=internal_user.id,
            email=internal_user.email,
            username=internal_user.username,
            firstname=internal_user.firstname,
            lastname=internal_user.lastname,
            role=to_public_user_role(internal_user.role_id),
        )

    def get_all_users(self) -> list[UserResponse]:
        users: list[InternalUser] = self.user_operations.get_all_users(self.db)
        return [self._internal_to_response(u) for u in users]

    def get_user_by_id(self, user_id: int) -> UserResponse:
        user: InternalUser | None = self.user_operations.get_user_by_id(self.db, user_id)
        if not user:
            raise UserNotFoundException(f"User with id {user_id} not found")
        return self._internal_to_response(user)

    def create_new_user(self, user_data: UserCreate) -> UserResponse:
        try:
            existing_user = self.user_operations.get_user_by_email(self.db, str(user_data.email))
            if existing_user:
                raise UserAlreadyExistsException("User with that email already exists")

            internal_create = self._to_internal_create(user_data)
            created_user: InternalUser = self.user_operations.create_new_user(
                self.db, internal_create
            )
            return self._internal_to_response(created_user)

        except UserAlreadyExistsException as e:
            raise e

        except DatabaseOperationException as e:
            raise DatabaseOperationException("Database operation failed") from e

        except Exception as e:
            raise DatabaseOperationException("Failed to create user") from e

    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        user = self.user_operations.get_user_by_id(self.db, user_id)
        if not user:
            raise UserNotFoundException(f"User with id {user_id} not found")
        if not user.is_active:
            raise UserNotFoundException(f"User with id {user_id} is not active")

        # Check if user tries to change password without providing current password
        if user_data.password and not user_data.current_password:
            raise UserNotFoundException("Current password is required to change password")
        
        # Check if user tries to change email to an email that is already taken by another user
        if user_data.email and user_data.email != user.email:
            existing_user = self.user_operations.get_user_by_email(self.db, str(user_data.email))
            if existing_user and existing_user.id != user_id:
                raise UserAlreadyExistsException("User with that email already exists")
        
        # Check old password if password change is requested
        if user_data.password and user_data.current_password:
            # Check if password is the same as the current one
            if self.password_hasher.verify_password(user_data.password._secret_value, user.password_hash):
                raise InvalidPasswordException("New password cannot be the same as the current password")
            if not self.password_hasher.verify_password(user_data.current_password._secret_value, user.password_hash):
                raise InvalidPasswordException("Current password is incorrect")

        internal_update = self._to_internal_update(user_data)
        updated_user: InternalUser | None = self.user_operations.update_user(
            self.db, user_id, internal_update
        )
        if not updated_user:
            raise UserNotFoundException(f"User with id {user_id} not found")

        return self._internal_to_response(updated_user)


    def delete_user(self, user_id: int) -> None:
        deleted: bool = self.user_operations.delete_user(self.db, user_id)

        if not deleted:
            raise UserNotFoundException(f"User with id {user_id} not found")