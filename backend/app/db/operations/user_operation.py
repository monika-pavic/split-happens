from __future__ import annotations

import logging
from logging import Logger
from typing import cast

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db.schemas.users import User
from app.models import UserCreate, UserUpdate
from app.exceptions import (
    DatabaseOperationException,
    EntityNotFound,
    FailedToGetUsersException,
)
from app.core.settings import get_config

cfg = get_config()


class UserOperations:
    """Database operations for users (CRUD)."""

    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)

    # ========================================================================
    # GET Operations
    # ========================================================================

    def get_all_users(self) -> list[User]:
        try:
            users = self.db.execute(select(User)).scalars().all()
            if users is None:  # defensive
                raise FailedToGetUsersException("Failed to retrieve users")
            return list(users)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute users query") from e

    def get_user_by_id(self, user_id: int) -> User:
        try:
            user = self.db.execute(
                select(User).where(User.id == user_id)
            ).scalar_one_or_none()
            if not user:
                raise EntityNotFound("User", {"id": user_id})
            return user
        except EntityNotFound:
            raise
        except Exception as e:
            raise DatabaseOperationException("Failed to get user by id") from e

    def get_user_by_email(self, user_email: str) -> User | None:
        try:
            return self.db.execute(
                select(User).where(User.email == user_email)
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to get user by email") from e

    def get_hashed_password_by_user(self, user_id: int) -> str | None:
        """
        Fetch only password column for authentication (optimization: avoids loading full User).
        Uses cast() to tell type checker this is str | None without runtime overhead.
        """
        try:
            result = self.db.execute(
                select(User.password).where(User.id == user_id)
            ).scalar_one_or_none()
            return cast(str | None, result)
        except Exception as e:
            raise DatabaseOperationException("Failed to get user password") from e

    # ========================================================================
    # CREATE Operations
    # ========================================================================

    def create_new_user(self, user_data: UserCreate) -> User:
        """
        Create new user with automatic role assignment and password hashing.
        Password is hashed via user_data.password.hashed() before storage.
        All new users get assigned the APP_ROLE_USER_ID role by default (configured in settings).
        """
        try:
            # Hash password from Pydantic model before storing in DB
            hashed_password = user_data.password.hashed()

            # Initialize user with default role (regular app user)
            # debits and group_memberships start empty; built up via transactions and group add
            new_user = User(
                username=user_data.username,
                email=user_data.email,
                password=hashed_password,
                first_name=user_data.firstname,
                last_name=user_data.lastname,
                is_active=True,
                role_id=cfg.APP_ROLE_USER_ID,  # Default role from settings
                debits=[],
                group_memberships=[],
            )

            self.db.add(new_user)
            self.db.commit()
            self.db.refresh(new_user)

            return new_user
        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback creating user")
            raise DatabaseOperationException("Failed to create new user") from e

    # ========================================================================
    # UPDATE Operations
    # ========================================================================

    def update_user(self, user_id: int, user_data: UserUpdate) -> User:
        try:
            user = self.db.execute(
                select(User).where(User.id == user_id)
            ).scalar_one_or_none()
            if not user:
                raise EntityNotFound("User", {"id": user_id})

            # nur Felder setzen, die nicht None sind
            if user_data.email is not None:
                user.email = user_data.email
            if user_data.first_name is not None:
                user.first_name = user_data.first_name
            if user_data.last_name is not None:
                user.last_name = user_data.last_name
            if user_data.password is not None:
                user.password = user_data.password.hashed()  # type: ignore[assignment]

            self.db.commit()
            self.db.refresh(user)
            return user

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback updating user")
            raise DatabaseOperationException("Failed to update user") from e

    # ========================================================================
    # DELETE Operations
    # ========================================================================

    def delete_user(self, user_id: int) -> None:
        try:
            user = self.db.execute(
                select(User).where(User.id == user_id)
            ).scalar_one_or_none()

            if not user:
                raise EntityNotFound("User", {"id": user_id})

            self.db.delete(user)
            self.db.commit()
            return None

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback deleting user")
            raise DatabaseOperationException("Failed to delete user") from e
