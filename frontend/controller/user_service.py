from models.user_model import UserBase
import httpx
from pydantic import TypeAdapter

def get_all_users():
    url = 'http://127.0.0.1:8000/api/v1/users/'
    response = httpx.get(url)
    response.raise_for_status()

    users_list_adapter = TypeAdapter(list[UserBase])

    users = users_list_adapter.validate_python(response.json())
    print([u.__repr_name__ for u in users])

