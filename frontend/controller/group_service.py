from models.group_model import *
import httpx
from pydantic import TypeAdapter
import flet as ft
from core.settings import get_config


cfg = get_config()


# def get_all_groups(page: ft.Page):

#     url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/groups/"

#     headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"} #!!! 
#     try:
#             response = httpx.get(url, headers=headers)
#             response.raise_for_status()
#             if response.status_code == 200:
#                 groups_list_adapter = TypeAdapter(list[GroupBase])

#                 groups = groups_list_adapter.validate_python(response.json())
#                 print([g.title for g in groups])
#                 return groups

#     except Exception as e:
#             print(f"Token validation request failed: {e}")
#     return None


def create_new_group(page: ft.Page,title: str,group_members: list[str]
) -> GroupResponse | None:

    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/groups/"

    mygroup = GroupCreate(
        title=title,
        group_members=group_members
    )

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}
    
    try:
        response = httpx.post(
                url,
                headers=headers,
                json=mygroup.model_dump(mode='json'))
        print(response)
        response.raise_for_status()
        print(response.json())
            
        adapter = TypeAdapter(GroupResponse.model_rebuild())
        group = adapter.validate_python(response.json())
        print(group)

        return group
    
    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)

    except Exception as e:
         print(f"Creating group failed: {e}")

    return None

def get_my_groups(page:ft.Page) -> list[MyGroupResponse] | None : 
    print("hallo")
    

    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/groups/my"

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}

    try: 
        response = httpx.get(url, headers=headers)
        response.raise_for_status()
        groups_list_adapter = TypeAdapter(list[MyGroupResponse])
        groups = groups_list_adapter.validate_python(response.json())

        return groups 

    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
    except Exception as e:
         print(e)