from sqlalchemy.orm import Session
from sqlalchemy import select

from db.schemas.users import User
from models import UserCreateInternal, UserInternal, UserResponse, UserUpdateInternal
from exceptions import (
    DatabaseOperationException,
    FailedToGetUsersException
)

class UserOperations:

    @staticmethod
    def _to_user_response(user: User) -> UserResponse:
        return UserResponse.model_validate(user)

    @staticmethod
    def _to_user_internal(user: User) -> UserInternal:
        return UserInternal(
            id=user.id,
            username=user.username,
            email=user.email,
            password_hash=str(user.password),
            is_active=bool(user.is_active),
            role_id=int(user.role_id),
        )

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> UserResponse | None:
        try:
            user = db.execute(select(User).where(User.id == user_id)).scalar_one_or_none()
            if user is None:
                return None
            return UserOperations._to_user_response(user)
        except Exception as e:
            raise DatabaseOperationException("Failed to get user by id") from e

    @staticmethod
    def get_user_internal_by_id(db: Session, user_id: int) -> UserInternal | None:
        try:
            user = db.execute(select(User).where(User.id == user_id)).scalar_one_or_none()
            if user is None:
                return None
            return UserOperations._to_user_internal(user)
        except Exception as e:
            raise DatabaseOperationException("Failed to get internal user by id") from e

    @staticmethod
    def get_user_internal_by_email(db: Session, user_email: str) -> UserInternal | None:
        try:
            user = db.execute(select(User).where(User.email == user_email)).scalar_one_or_none()
            if user is None:
                return None
            return UserOperations._to_user_internal(user)
        except Exception as e:
            raise DatabaseOperationException("Failed to get internal user by email") from e

    @staticmethod
    def get_all_users(db: Session) -> list[UserResponse]:
        try:
            users = db.execute(select(User)).scalars().all()
            if users is None:
                raise FailedToGetUsersException(
                    "Failed to retrieve users from database"
                )
            return [UserOperations._to_user_response(u) for u in users]
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to execute users query"
            ) from e

    @staticmethod
    def create_new_user(db: Session, user_data: UserCreateInternal) -> UserResponse:
        try:
            new_user = User(
                username=user_data.username,
                email=user_data.email,
                password=user_data.password_hash,
                first_name=user_data.firstname,
                last_name = user_data.lastname,
                is_active=user_data.is_active,
                role_id=user_data.role_id,
                debits = [],
                groups = []
            )

            db.add(new_user)
            db.commit()
            db.refresh(new_user)

            return UserOperations._to_user_response(new_user)
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to create new user"
            ) from e


    @staticmethod
    def update_user(db: Session, user_id: int, user_data: UserUpdateInternal) -> UserResponse | None:
        try:
            user = db.execute(select(User).where(User.id == user_id)).scalar_one_or_none()
            if not user:
                return None

            # nur Felder setzen, die nicht None sind
            if user_data.email is not None:
                user.email = user_data.email
            if user_data.firstname is not None:
                user.first_name = user_data.firstname
            if user_data.lastname is not None:
                user.last_name = user_data.lastname
            if user_data.password_hash is not None:
                user.password = user_data.password_hash

            db.commit()
            db.refresh(user)
            return UserOperations._to_user_response(user)

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to update user"
            ) from e

    @staticmethod
    def delete_user(db: Session, user_id: int) -> bool:
        try:
            user = db.execute(
                select(User).where(User.id == user_id)
            ).scalar_one_or_none()

            if not user:
                return False

            db.delete(user)
            db.commit()
            return True

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to delete user"
            ) from e
