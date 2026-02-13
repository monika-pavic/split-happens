from models.group_model import GroupBase, GroupCreate, GroupResponse
import httpx
from pydantic import TypeAdapter
import flet as ft
from core.settings import AppConfig

API_BASE_URL = AppConfig.BACKEND_URL

def get_all_groups(page: ft.Page):
    url = f"{API_BASE_URL}/groups/"

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"} #!!! 
    try:
            response = httpx.get(url, headers=headers)
            response.raise_for_status()
            if response.status_code == 200:
                groups_list_adapter = TypeAdapter(list[GroupBase])

                groups = groups_list_adapter.validate_python(response.json())
                print([g.title for g in groups])
                return groups

    except Exception as e:
            print(f"Token validation request failed: {e}")
    return None


# Do this here!!!! Implement correctly!!

def get_groups_of_user(page: ft.Page) -> list[GroupResponse] | None:

    url = f"{API_BASE_URL}/groups/me"

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}

    try:
        response = httpx.get(url, headers=headers)
        response.raise_for_status()

        if response.status_code == 200:
            groups_list_adapter = TypeAdapter(list[GroupResponse])
            groups = groups_list_adapter.validate_python(response.json())

            groups = groups_list_adapter.validate_python(response.json())
            group_titles = [g.title for g in groups]

            print(group_titles)
            

    except Exception as e:
        print(f"Fetching groups failed: {e}")

    return None

#models not correct yet but POST request worked!
def create_new_group(page: ft.Page,title: str,group_members: list[str]
) -> GroupResponse | None:

    url = f"{API_BASE_URL}/groups/"

    mygroup = GroupCreate(
        title=title,
        group_members=group_members
    )

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}
    
    try:
        response = httpx.post(url, headers=headers, json=mygroup.model_dump())
        response.raise_for_status()
        
        adapter = TypeAdapter(GroupResponse)
        group = adapter.validate_python(response.json())

        return group.title
    
    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)

    except Exception as e:
        print(f"Creating group failed: {e}")

    return None