from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from pydantic import ValidationError as PydanticValidationError

from app.db.operations.user_operation import UserOperations
from app.db.schemas.users import User
from app.models.user_model import UserResponse, UserCreate, UserUpdate
from app.exceptions import (
    EntityNotFound,
    FailedToGetUsersException,
    UserAlreadyExistsException,
    UserNotFoundException,
)



class UserService:
    """User CRUD and authentication operations layer.
    - Wraps UserOperations with Pydantic validation and error handling
    - Converts database entities to response models
    """
    def __init__(
        self,
        db: Session,
        users: UserOperations | None = None,
        logger: Logger | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.users = users or UserOperations(db, logger=self.logger)

    # ========================================================================
    # GET Operations
    # ========================================================================

    def get_all_users(self) -> list[UserResponse]:
        """Fetch all users from database with Pydantic validation."""
        """Fetch all users from database with Pydantic validation."""
        database_users: list[User] = self.users.get_all_users()
        try:
            return [
                UserResponse.model_validate(u, from_attributes=True)
                for u in database_users
            ]
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failed to convert database users to response model") from e

    def get_user_by_id(self, user_id: int) -> UserResponse:
        """Fetch user by ID with validation and error handling."""
        """Fetch user by ID with validation and error handling."""
        try:
            user: User = self.users.get_user_by_id(user_id)
        except EntityNotFound as e:
            raise UserNotFoundException(f"User with id {user_id} not found") from e
        try:
            return UserResponse.model_validate(user, from_attributes=True)
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failed to convert database user to pydantic model") from e

    # ========================================================================
    # CREATE Operations
    # ========================================================================

    def create_new_user(self, user_data: UserCreate) -> UserResponse:
        """Create new user with duplicate email check and validation."""
        """Create new user with duplicate email check and validation."""
        existing_user: User | None = self.users.get_user_by_email(str(user_data.email))
        if existing_user:
            raise UserAlreadyExistsException("User with that email already exists")
        try:
            new_user = self.users.create_new_user(user_data)
            return UserResponse.model_validate(new_user, from_attributes=True)
        except PydanticValidationError as e:
            raise FailedToGetUsersException(
                "Failed to convert created user to response model"
            ) from e

    # ========================================================================
    # UPDATE Operations
    # ========================================================================

    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        """Update user by ID with validation and error handling."""
        """Update user by ID with validation and error handling."""
        try:
            updated_user: User = self.users.update_user(user_id, user_data)
        except EntityNotFound as e:
            raise UserNotFoundException(f"User with id {user_id} not found") from e
        try:
            return UserResponse.model_validate(updated_user, from_attributes=True)
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failed to convert updated user") from e

    # ========================================================================
    # DELETE Operations
    # ========================================================================

    def delete_user(self, user_id: int) -> None:
        """Delete user by ID with error handling."""
        try:
            self.users.delete_user(user_id)
        except EntityNotFound as e:
            raise UserNotFoundException(f"User with id {user_id} not found") from e
        
    