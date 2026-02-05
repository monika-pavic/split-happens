from sqlalchemy.orm import Session
from sqlalchemy import select

from db.schemas.users import User
from models import InternalUser, InternalUserCreate, InternalUserUpdate
from models.custom_types import UserRole
from exceptions import (
    DatabaseOperationException,
    FailedToGetUsersException
)

class UserOperations:

    @staticmethod
    def _to_internal_user(user: User) -> InternalUser:
        return InternalUser(
            id=user.id,
            username=user.username,
            email=user.email,
            firstname=user.first_name,
            lastname=user.last_name,
            password_hash=str(user.password),
            is_active=bool(user.is_active),
            role_id=UserRole(user.role_id),
        )

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> InternalUser | None:
        try:
            user = db.execute(select(User).where(User.id == user_id)).scalar_one_or_none()
            if user is None:
                return None
            return UserOperations._to_internal_user(user)
        except Exception as e:
            raise DatabaseOperationException("Failed to get user by id") from e

    @staticmethod
    def get_user_by_email(db: Session, user_email: str) -> InternalUser | None:
        try:
            user = db.execute(select(User).where(User.email == user_email)).scalar_one_or_none()
            if user is None:
                return None
            return UserOperations._to_internal_user(user)
        except Exception as e:
            raise DatabaseOperationException("Failed to get user by email") from e

    @staticmethod
    def get_all_users(db: Session) -> list[InternalUser]:
        try:
            users = db.execute(select(User)).scalars().all()
            if users is None:
                raise FailedToGetUsersException(
                    "Failed to retrieve users from database"
                )
            return [UserOperations._to_internal_user(u) for u in users]
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to execute users query"
            ) from e

    @staticmethod
    def create_new_user(db: Session, user_data: InternalUserCreate) -> InternalUser:
        try:
            new_user = User(
                username=user_data.username,
                email=user_data.email,
                password=user_data.password_hash,
                first_name=user_data.firstname,
                last_name = user_data.lastname,
                is_active=user_data.is_active,
                role_id=user_data.role_id.value,
                debits = [],
                groups = []
            )

            db.add(new_user)
            db.commit()
            db.refresh(new_user)

            return UserOperations._to_internal_user(new_user)
        except Exception as e:
            db.rollback()
            raise DatabaseOperationException(
                "Failed to create new user"
            ) from e


    @staticmethod
    def update_user(db: Session, user_id: int, user_data: InternalUserUpdate) -> InternalUser | None:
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
            if user_data.is_active is not None:
                user.is_active = user_data.is_active
            if user_data.role_id is not None:
                user.role_id = user_data.role_id.value

            db.commit()
            db.refresh(user)
            return UserOperations._to_internal_user(user)

        except Exception as e:
            db.rollback()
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
            db.rollback()
            raise DatabaseOperationException(
                "Failed to delete user"
            ) from e
