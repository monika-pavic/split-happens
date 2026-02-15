import httpx
import flet as ft
from pydantic import TypeAdapter
from typing import Optional, Any
from core.settings import get_config
from models.balance_model import BalanceBase, BalanceResponse


cfg = get_config()
API_BASE_URL = cfg.BACKEND_URL + cfg.API_VERSION_PATH


def _auth_headers(page: ft.Page) -> dict:
    token = page.session.get("auth_token")
    return {"Authorization": f"Bearer {token}"} if token else {}


def get_pending_settlements(page: ft.Page, group_id: int) -> Optional[list[dict[str, Any]]]:
    url = f"{API_BASE_URL}/settlements/group/{group_id}/pending"
    try:
        r = httpx.get(url, headers=_auth_headers(page), timeout=10.0)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print("Settlement GET pending error:", e)
        return None


def get_settlement_detail(page: ft.Page, settlement_id: int) -> Optional[dict[str, Any]]:
    url = f"{API_BASE_URL}/settlements/{settlement_id}"
    try:
        r = httpx.get(url, headers=_auth_headers(page), timeout=10.0)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print("Settlement GET detail error:", e)
        return None


def mark_settlement_paid(page: ft.Page, settlement_id: int) -> bool:
    url = f"{API_BASE_URL}/settlements/{settlement_id}/mark-paid"
    try:
        r = httpx.patch(url, headers=_auth_headers(page), timeout=10.0)
        r.raise_for_status()
        return True
    except Exception as e:
        print("Settlement PATCH mark-paid error:", e)
        return False


def calculate_settlements(page: ft.Page, group_id: int) -> Optional[list[dict[str, Any]]]:
    url = f"{API_BASE_URL}/settlements/group/{group_id}/calculate"
    try:
        r = httpx.post(url, headers=_auth_headers(page), timeout=20.0)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print("Settlement POST calculate error:", e)
        return None


def delete_settlement(page: ft.Page, settlement_id: int) -> bool:
    url = f"{API_BASE_URL}/settlements/{settlement_id}"
    try:
        r = httpx.delete(url, headers=_auth_headers(page), timeout=10.0)
        # 204 = ok
        return r.status_code == 204
    except Exception as e:
        print("Settlement DELETE error:", e)
        return False

#BRAUCHE BALANCE MODEL!! NICHT SETTLEMENT
def get_my_group_balance(page: ft.Page, group_id: int, user_id:int) -> BalanceResponse:
    url = f"{API_BASE_URL}/settlements/groups/{group_id}/my_balance"

    try:
        response = httpx.get(
            url,
            headers=_auth_headers(page),
            timeout=20,
        )

        balance_adapter = TypeAdapter(BalanceResponse)
        balance: BalanceResponse = balance_adapter.validate_python(response.json())

        return balance
    
    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
    except Exception as e:
        print("Error fetching balance:", e)

    return None