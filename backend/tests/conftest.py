import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient
from types import SimpleNamespace

from app.main import app
from app.db.schemas.base import Base
from app.db.session import get_db_session
from app.db.schemas.roles import Role
from app.auth.jwt_bearer import validate_access_token, validate_access_token_roles
from app.models.custom_types.role_type import UserRole




@pytest.fixture(scope="function")
def client(db):
    def override_get_db():
        yield db

    fake_admin = SimpleNamespace(
        user_id=1,
        role="admin",
        email="admin@test.com",
    )

    def override_validate_access_token():
        return fake_admin

    # 👉 DAS ist entscheidend
    admin_dependency = validate_access_token_roles(UserRole.Admin)

    app.dependency_overrides[get_db_session] = override_get_db
    app.dependency_overrides[validate_access_token] = override_validate_access_token
    app.dependency_overrides[admin_dependency] = lambda: fake_admin

    with TestClient(app) as c:
        yield c

    app.dependency_overrides.clear()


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
