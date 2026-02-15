import pytest
from app.db.schemas.categories import Category
from app.db.schemas.base import Base

def test_get_all_categories(client):
    response = client.get("/api/v1/categories/")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2

    names = [c["name"] for c in data]
    assert "food" in names
    assert "transport" in names

def test_get_category_by_id(client):
    response = client.get("/api/v1/categories/1")

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "food"

def test_get_category_by_id_not_found(client):
    response = client.get("/api/v1/categories/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found"


@pytest.fixture
def empty_category_client(client, db):
    db.query(Category).delete()
    db.commit()
    return client

def test_get_all_categories_not_found(empty_category_client):
    response = empty_category_client.get("/api/v1/categories/")

    assert response.status_code == 404
    assert response.json()["detail"] == "No categories found"
