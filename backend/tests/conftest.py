import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.main import app
from app.db.schemas.base import Base
from app.db.session import get_db_session

# Schemas zum Seeden
from app.db.schemas.categories import Category
from app.db.schemas.roles import Role
from app.db.schemas.users import User

# Auth override
from app.auth.jwt_bearer import validate_access_token
from app.models.token_model import TokenData


# -------------------------------------------------
# Test Database (SQLite In-Memory)
# -------------------------------------------------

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


# -------------------------------------------------
# DB Session Fixture
# -------------------------------------------------

@pytest.fixture(scope="function")
def db():
    # Create schema
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()

    # -----------------------------
    # Seed REQUIRED base data
    # -----------------------------

    # Categories (for Transaction tests)
    session.add_all([
        Category(name="food"),
        Category(name="transport"),
    ])

    # Roles (for Auth / Login)
    user_role = Role(id=1, name="user")
    session.add(user_role)


    session.commit()

    yield session

    session.close()
    Base.metadata.drop_all(bind=engine)


# -------------------------------------------------
# FastAPI TestClient Fixture
# -------------------------------------------------

@pytest.fixture(scope="function")
def client(db):
    # Override DB dependency
    def override_get_db():
        yield db

    # Override JWT validation
    def override_validate_access_token():
        return TokenData(
            user_id=1,
            role="admin",
            email="test@mail.com",
        )

    app.dependency_overrides[get_db_session] = override_get_db
    app.dependency_overrides[validate_access_token] = override_validate_access_token

    with TestClient(app) as c:
        yield c

    app.dependency_overrides.clear()
