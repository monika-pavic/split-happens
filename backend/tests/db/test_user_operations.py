import pytest
from app.db.operations.user_operation import UserOperations
from app.models.user_model import UserCreate, UserUpdate
from app.exceptions import EntityNotFound
from app.db.schemas.users import User


# ==========================================================
# CREATE
# ==========================================================

def test_create_user_success(db):
    ops = UserOperations(db)

    user_data = UserCreate(
        username="testuser",
        email="test@mail.com",
        password="Password1!",
        firstname="Max",
        lastname="Mustermann",
    )

    user = ops.create_new_user(user_data)

    assert user.id is not None
    assert user.email == "test@mail.com"
    assert user.username == "testuser"
    assert user.is_active is True
    assert user.password != "Password1!"  # password must be hashed


# ==========================================================
# GET
# ==========================================================

def test_get_user_by_id_success(db):
    ops = UserOperations(db)

    user_data = UserCreate(
        username="user2",
        email="user2@mail.com",
        password="Password1!",
        firstname="Anna",
        lastname="Test",
    )

    created = ops.create_new_user(user_data)
    fetched = ops.get_user_by_id(created.id)

    assert fetched.id == created.id
    assert fetched.email == "user2@mail.com"


def test_get_user_by_id_not_found(db):
    ops = UserOperations(db)

    with pytest.raises(EntityNotFound):
        ops.get_user_by_id(999)


def test_get_all_users(db):
    ops = UserOperations(db)

    user1 = UserCreate(
        username="u1",
        email="u1@mail.com",
        password="Password1!",
        firstname="A",
        lastname="B",
    )

    user2 = UserCreate(
        username="u2",
        email="u2@mail.com",
        password="Password1!",
        firstname="C",
        lastname="D",
    )

    ops.create_new_user(user1)
    ops.create_new_user(user2)

    users = ops.get_all_users()

    assert len(users) == 2


# ==========================================================
# UPDATE
# ==========================================================

def test_update_user_success(db):
    ops = UserOperations(db)

    user_data = UserCreate(
        username="updateuser",
        email="update@mail.com",
        password="Password1!",
        firstname="Old",
        lastname="Name",
    )

    user = ops.create_new_user(user_data)

    update_data = UserUpdate(
        email="new@mail.com",
        first_name="New",
    )

    updated = ops.update_user(user.id, update_data)

    assert updated.email == "new@mail.com"
    assert updated.first_name == "New"


def test_update_user_not_found(db):
    ops = UserOperations(db)

    update_data = UserUpdate(email="x@mail.com")

    with pytest.raises(EntityNotFound):
        ops.update_user(999, update_data)


# ==========================================================
# DELETE
# ==========================================================

def test_delete_user_success(db):
    ops = UserOperations(db)

    user_data = UserCreate(
        username="deleteuser",
        email="delete@mail.com",
        password="Password1!",
        firstname="Del",
        lastname="User",
    )

    user = ops.create_new_user(user_data)

    ops.delete_user(user.id)

    with pytest.raises(EntityNotFound):
        ops.get_user_by_id(user.id)


def test_delete_user_not_found(db):
    ops = UserOperations(db)

    with pytest.raises(EntityNotFound):
        ops.delete_user(12345)
