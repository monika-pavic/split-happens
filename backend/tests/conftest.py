import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.db.schemas.base import Base
from app.db.session import get_db_session
from app.db.schemas.categories import Category
from app.db.schemas.roles import Role
from app.auth.jwt_bearer import validate_jwt_user


# ---------------------------------
# Test Database
# ---------------------------------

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


# ---------------------------------
# DB Fixture
# ---------------------------------

@pytest.fixture(scope="function")
def db():

    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()

    # ---- Seed Categories ----
    session.add(Category(name="food"))
    session.add(Category(name="transport"))

    # ---- Seed Default Role (für Users zwingend!) ----
    session.add(Role(id=1, name="user"))

    session.commit()

    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


# ---------------------------------
# Client Fixture
# ---------------------------------

@pytest.fixture(scope="function")
def client(db):

    def override_get_db():
        yield db

    def override_jwt():
        return 1  # fake user_id

    app.dependency_overrides[get_db_session] = override_get_db
    app.dependency_overrides[validate_jwt_user] = override_jwt

    with TestClient(app) as c:
        yield c

    app.dependency_overrides.clear()
