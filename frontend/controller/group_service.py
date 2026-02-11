from models.group_model import *
import httpx
from pydantic import TypeAdapter
import flet as ft

def get_all_groups(page: ft.Page):
    url = 'http://127.0.0.1:8000/api/v1/groups/'

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"} #!!! 
    try:
            response = httpx.get(url, headers=headers)
            response.raise_for_status()
            if response.status_code == 200:
                groups_list_adapter = TypeAdapter(list[GroupBase])

                groups = groups_list_adapter.validate_python(response.json())
                print([g.title for g in groups])
                

    except Exception as e:
            print(f"Token validation request failed: {e}")
    return False


# Do this here!!!! Implement correctly!!

def get_groups_of_user(page: ft.Page) -> GroupResponse | None:
    url = "http://127.0.0.1:8000/api/v1/groups/me" # help

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}

    try:
        response = httpx.get(url, headers=headers)
        response.raise_for_status()

        if response.status_code == 200:
            groups_list_adapter = TypeAdapter(GroupResponse)
            groups = groups.validate_python(response.json())

            groups = groups_list_adapter.validate_python(response.json())
            group_titles = [g.title for g in groups]

            print(group_titles)
            

    except Exception as e:
        print(f"Fetching groups failed: {e}")

    return None

#models not correct yet but POST request worked!
def create_new_group(page: ft.Page,title: str#,group_members: list[str]
) -> GroupResponse | None:

    url = "http://127.0.0.1:8000/api/v1/groups/"

    mygroup = GroupCreate(
        title="hallo!",
        group_members=["admin@example.com"]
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