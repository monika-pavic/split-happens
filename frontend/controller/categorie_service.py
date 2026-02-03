from models.categories_model import CategoryBase
import httpx
from pydantic import TypeAdapter
from core.settings import get_config


cfg = get_config()


def get_categories():
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/categories/"
    response = httpx.get(url)
    response.raise_for_status()

    adapter = TypeAdapter(list[CategoryBase])

    return adapter.validate_python(response.json())
    

