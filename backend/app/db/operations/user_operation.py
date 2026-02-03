from sqlalchemy.orm import Session
from sqlalchemy import select

from db.schemas.users import User
from models import UserCreate, UserUpdate
from exceptions import (
    DatabaseOperationException,
    FailedToGetUsersException
)

class UserOperations:

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> User | None:
        return db.execute(
            select(User).where(User.id == user_id)
        ).scalar_one_or_none()

    @staticmethod
    def get_hashed_password_by_user(db: Session, user_id: int) -> str | None:
        return db.execute(
            select(User.password).where(User.id == user_id)
        ).scalar_one_or_none()

    @staticmethod
    def get_user_by_email(db: Session, user_email: str) -> User | None:
        return db.execute(
            select(User).where(User.email == user_email)
        ).scalar_one_or_none()

    @staticmethod
    def get_all_users(db: Session) -> list[User]:
        try:
            users = db.execute(select(User)).scalars().all()
            if users is None:
                raise FailedToGetUsersException(
                    "Failed to retrieve users from database"
                )
            return users
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to execute users query"
            ) from e

    @staticmethod
    def create_new_user(db: Session, user_data: UserCreate) -> User:
        try:
            new_user = User(
                username=user_data.username,
                email=user_data.email,
                password=user_data.password,
                first_name=user_data.firstname,
                last_name = user_data.lastname,
                is_active=True,
                role_id = 1,
                debits = [],
                groups = []
            )

            db.add(new_user)
            db.commit()
            db.refresh(new_user)

            return new_user
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to create new user"
            ) from e


    @staticmethod
    def update_user(db: Session, user_id: int, user_data: UserUpdate) -> User:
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
            if user_data.password is not None:
                user.password = user_data.password

            db.commit()
            db.refresh(user)
            return user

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
