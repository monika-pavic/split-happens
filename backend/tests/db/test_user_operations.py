from sqlalchemy import text

from app.db.operations import UserOperations
from app.models import UserCreate


def clear_users(db):
    db.execute(text("DELETE FROM users"))
    db.commit()


def test_create_user_success(db):
    clear_users(db)
    ops = UserOperations(db)

    user = ops.create_new_user(
        UserCreate(
            username="testuser",
            email="test@mail.com",
            password="Password1!",
            firstname="Max",
            lastname="Mustermann",
        )
    )

    assert user.id is not None


def test_get_all_users(db):
    clear_users(db)
    ops = UserOperations(db)

    ops.create_new_user(
        UserCreate(
            username="u1",
            email="u1@mail.com",
            password="Password1!",
            firstname="A",
            lastname="B",
        )
    )

    ops.create_new_user(
        UserCreate(
            username="u2",
            email="u2@mail.com",
            password="Password1!",
            firstname="C",
            lastname="D",
        )
    )

    users = ops.get_all_users()
    assert len(users) == 2
