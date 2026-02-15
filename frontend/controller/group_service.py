from models.group_model import GroupCreate, GroupResponse, MyGroupResponse, GroupMember
import httpx
from pydantic import TypeAdapter
import flet as ft
from core.settings import get_config


cfg = get_config()


def _auth_headers(page: ft.Page) -> dict:
    token = page.session.get("auth_token")
    return {"Authorization": f"Bearer {token}"} if token else {}


def create_new_group(page: ft.Page, title: str, group_members: list[str]) -> GroupResponse | None:
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/groups/"

    mygroup = GroupCreate(
        title=title,
        group_members=group_members
    )

    try:
        response = httpx.post(
            url,
            headers=_auth_headers(page),
            json=mygroup.model_dump(mode="json"),
        )
        response.raise_for_status()

        adapter = TypeAdapter(GroupResponse)
        group = adapter.validate_python(response.json())

        return group

    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
    except Exception as e:
        print(f"Creating group failed: {e}")

    return None

def get_my_groups(page: ft.Page) -> list[MyGroupResponse] | None:
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/groups/my"

    try:
        response = httpx.get(url, headers=_auth_headers(page))
        response.raise_for_status()

        groups_list_adapter = TypeAdapter(list[MyGroupResponse])
        groups = groups_list_adapter.validate_python(response.json())

        return groups

    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
    except Exception as e:
        print(e)

    return None


def get_group_members(page: ft.Page, group_id: int) -> list[GroupMember]:
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/groups/{group_id}/members"

    try:
        response = httpx.get(
            url,
            headers=_auth_headers(page),
            timeout=20,
        )

        member_list_adapter = TypeAdapter(list[GroupMember])
        members = member_list_adapter.validate_python(response.json())

        return members

    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
    except Exception as e:
        print(e)

    return None



