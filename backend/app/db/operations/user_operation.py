from sqlalchemy.orm import Session
from sqlalchemy import select

from db.schemas.users import User
from models.user_model import UserCreate
from exceptions import (
    DatabaseOperationException,
    FailedToGetUsersException,
)

class UserOperations:

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> User | None:
        return db.execute(
            select(User).where(User.id == user_id)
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
                name=user_data.name,
                email=user_data.email,
                password=user_data.password,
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
