import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.db.schemas.base import Base
from app.db.schemas.roles import Role
from app.db.schemas.users import User
from app.db.session import get_db_session


# ------------------------------------------------------------------
# Test Database
# ------------------------------------------------------------------

engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# ------------------------------------------------------------------
# DB Fixture
# ------------------------------------------------------------------

@pytest.fixture(scope="function")
def db():
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()

    session.add_all([
        Role(id=1, name="admin"),
        Role(id=2, name="user"),
    ])
    session.commit()

    yield session

    session.close()
    Base.metadata.drop_all(bind=engine)


# ------------------------------------------------------------------
# Client
# ------------------------------------------------------------------

@pytest.fixture
def client(db):
    app.dependency_overrides[get_db_session] = lambda: db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------

def register_user(client, email, username, password="Password1!"):
    return client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "username": username,
            "password": password,
            "firstname": "Test",
            "lastname": "User",
        },
    )


def login(client, email, password="Password1!"):
    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": email,
            "password": password,
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def promote_to_admin(db, email):
    user = db.query(User).filter(User.email == email).one()
    user.role_id = 1
    db.commit()


# ------------------------------------------------------------------
# Tests (ADMIN)
# ------------------------------------------------------------------

def test_get_all_users_admin_success(client, db):
    register_user(client, "admin@mail.com", "admin")
    promote_to_admin(db, "admin@mail.com")
    headers = login(client, "admin@mail.com")

    register_user(client, "u1@mail.com", "u1")
    register_user(client, "u2@mail.com", "u2")

    response = client.get("/api/v1/users/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) >= 3


def test_get_all_users_empty(client, db):
    register_user(client, "admin@mail.com", "admin")
    promote_to_admin(db, "admin@mail.com")
    headers = login(client, "admin@mail.com")

    response = client.get("/api/v1/users/", headers=headers)

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_user_by_id_admin_success(client, db):
    register_user(client, "admin@mail.com", "admin")
    promote_to_admin(db, "admin@mail.com")
    headers = login(client, "admin@mail.com")

    user_resp = register_user(client, "user@mail.com", "user").json()

    response = client.get(f"/api/v1/users/{user_resp['id']}", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == "user@mail.com"


def test_get_user_by_id_not_found(client, db):
    register_user(client, "admin@mail.com", "admin")
    promote_to_admin(db, "admin@mail.com")
    headers = login(client, "admin@mail.com")

    response = client.get("/api/v1/users/999", headers=headers)
    assert response.status_code == 404


# ------------------------------------------------------------------
# Tests (USER)
# ------------------------------------------------------------------

def test_update_user_self_success(client):
    register_user(client, "me@mail.com", "me")
    headers = login(client, "me@mail.com")

    response = client.patch(
        "/api/v1/users/1",
        json={"first_name": "Updated"},
        headers=headers,
    )

    assert response.status_code == 200
    assert response.json()["first_name"] == "Updated"


def test_update_user_not_authorized(client):
    register_user(client, "u1@mail.com", "u1")
    register_user(client, "u2@mail.com", "u2")

    headers = login(client, "u1@mail.com")

    response = client.patch(
        "/api/v1/users/2",
        json={"first_name": "Hack"},
        headers=headers,
    )

    assert response.status_code == 403


def test_delete_user_self_success(client):
    register_user(client, "del@mail.com", "del")
    headers = login(client, "del@mail.com")

    response = client.delete("/api/v1/users/1", headers=headers)
    assert response.status_code == 204


def test_delete_user_not_authorized(client):
    register_user(client, "u1@mail.com", "u1")
    register_user(client, "u2@mail.com", "u2")

    headers = login(client, "u1@mail.com")

    response = client.delete("/api/v1/users/2", headers=headers)
    assert response.status_code == 403
