from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from db.schemas.users import User
from models.user_model import UserResponse, UserCreate, UserUpdate
from exceptions import (
    EntityNotFound,
    FailedToGetUsersException,
    UserAlreadyExistsException,
    UserNotFoundException,
)
from pydantic import ValidationError as PydanticValidationError

class UserService:
    def __init__(
        self,
        db: Session,
        users: UserOperations | None = None,
        logger: Logger | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.users = users or UserOperations(db, logger=self.logger)

    def get_all_users(self) -> list[UserResponse]:
        database_users: list[User] = self.users.get_all_users()
        try:
            return [
                UserResponse.model_validate(u, from_attributes=True)
                for u in database_users
            ]
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failed to convert database users to response model") from e

    def get_user_by_id(self, user_id: int) -> UserResponse:
        try:
            user: User = self.users.get_user_by_id(user_id)
        except EntityNotFound as e:
            raise UserNotFoundException(f"User with id {user_id} not found") from e
        try:
            return UserResponse.model_validate(user, from_attributes=True)
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failes to convert database users to pydantic model") from e


    def create_new_user(self, user_data: UserCreate) -> UserResponse:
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
        
    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        try:
            updated_user: User = self.users.update_user(user_id, user_data)
        except EntityNotFound as e:
            raise UserNotFoundException(f"User with id {user_id} not found") from e

        try:
            return UserResponse.model_validate(updated_user, from_attributes=True)
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failed to convert updated user") from e



    def delete_user(self, user_id: int) -> None:
        try:
            self.users.delete_user(user_id)
        except EntityNotFound as e:
            raise UserNotFoundException(f"User with id {user_id} not found") from e
        
    
