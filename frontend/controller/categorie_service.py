from models.categories_model import CategoryBase
import httpx
from pydantic import TypeAdapter


def get_categories():
    url = 'http://127.0.0.1:8000/api/v1/categories/'

    response = httpx.get(url)
    response.raise_for_status()

    adapter = TypeAdapter(list[CategoryBase])

    return adapter.validate_python(response.json())
    

