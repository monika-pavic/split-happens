import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.seed import seed_database
from app.db.schemas.base import Base

from app.db.schemas.categories import Category
from app.models.custom_types.category_type import CategoryType



@pytest.fixture(scope="function")
def db():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
    )

    Base.metadata.create_all(bind=engine)

    session = TestingSessionLocal()

    for cat in CategoryType:
        session.add(Category(name=cat.value))

    session.commit()


    try:
        yield session
    finally:
        session.close()
