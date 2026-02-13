from models.user_model import UserBase, UserResponse
import httpx
from pydantic import TypeAdapter
import flet as ft
from core.settings import AppConfig

API_BASE_URL = AppConfig.BACKEND_URL

def get_all_users(page: ft.Page):

    url = f"{API_BASE_URL}/users/"

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"} #!!! 
    try:
            response = httpx.get(url, headers=headers)
            response.raise_for_status()
            
            if response.status_code == 200:
                users_list_adapter = TypeAdapter(list[UserBase])

                users = users_list_adapter.validate_python(response.json())
                return users
            
    except Exception as e:
            print(f"Token validation request failed: {e}")
    return None

def get_current_user(page: ft.Page) -> UserResponse | None:

    url = f"{API_BASE_URL}/users/me"

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}

    try:
        response = httpx.get(url, headers=headers)
        response.raise_for_status()

        if response.status_code == 200:
            user_adapter = TypeAdapter(UserResponse)
            user = user_adapter.validate_python(response.json())

            print(f"Current user: {user.username}")

            return user

    except Exception as e:
        print(f"Fetching current user failed: {e}")

    return None