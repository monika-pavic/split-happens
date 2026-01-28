from models.categories import CategoryBase
import httpx
from pydantic import TypeAdapter


def test_request():
    url = 'http://127.0.0.1:8000/api/v1/categories'

    response = httpx.get(url)
    response.raise_for_status()

    categorie_list_adapter = TypeAdapter(list[CategoryBase])

    categories = categorie_list_adapter.validate_python(response.json())
    print([u.name for u in categories])

