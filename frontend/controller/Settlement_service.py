import httpx
import flet as ft
from typing import Optional, Any
from core.settings import get_config

cfg = get_config()
API_BASE_URL = cfg.BACKEND_URL + cfg.API_VERSION_PATH


def get_group_balance(page: ft.Page, group_id: int) -> Optional[Any]:
    url = f"{API_BASE_URL}/settlements/group/{group_id}"
    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}

    try:
        response = httpx.get(url, headers=headers, timeout=10.0)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print("Settlement GET error:", e)
        return None
