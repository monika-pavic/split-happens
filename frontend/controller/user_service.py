from models.user_model import UserBase
import httpx
from pydantic import TypeAdapter
import flet as ft

def get_all_users(page: ft.Page):
    url = 'http://127.0.0.1:8000/api/v1/users/'

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"} #!!! 
    try:
            response = httpx.get(url, headers=headers)
            response.raise_for_status()
            if response.status_code == 200:
                users_list_adapter = TypeAdapter(list[UserBase])

                users = users_list_adapter.validate_python(response.json())
                print([u.__repr_name__ for u in users])
    except Exception as e:
            print(f"Token validation request failed: {e}")
    return False




