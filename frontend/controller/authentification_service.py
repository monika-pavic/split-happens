from models.token_model import BearerToken #, TokenPayload
from models.user_model import *
from core.exceptions import FailedToLoginException
import httpx
from pydantic import TypeAdapter
from core.settings import get_config
from datetime import datetime
from flet.security import encrypt, decrypt
import flet as ft
from controller.user_service import get_current_user



cfg = get_config()
secret_key = cfg.FLET_SECRET_KEY



def check_current_token(page: ft.Page) -> bool:
    # johannes fix this later pease
    # if page.client_storage.contains_key("auth_token"):

    #     url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/users/me"
    #     encrypted_token: str = str(page.client_storage.get("auth_token"))
    #     if not encrypted_token:
    #         return False
    #     decrypted_token = decrypt(encrypted_token, secret_key)
    #     headers = {"Authorization": f"Bearer {decrypted_token}"} #!!! 
    #     try:
    #         response = httpx.get(url, headers=headers)
    #         response.raise_for_status()
    #         if response.status_code == 200:
    #             page.session.set("auth_token", decrypted_token)
    #             return True
    #     except Exception as e:
    #         print(f"Token validation request failed: {e}")
    return False


def login(page, email: str, password: str):

    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/auth/login"
    # Send login request url form encoded data
    response = httpx.post(
        url,
        data={"username": email, "password": password},
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    try:
        response.raise_for_status()
    except httpx.HTTPStatusError:
        raise FailedToLoginException("Invalid email or password.")
    
    if response.status_code != 200:
        raise FailedToLoginException(f"Login failed: {response.status_code} - {response.text}")
    try:
        token = TypeAdapter(BearerToken)
        bearer: BearerToken = token.validate_python(response.json())
        print(f"Received token: {bearer.access_token}")
        encrypred_jwt: str = encrypt(bearer.access_token, secret_key)
        # Set the encrypted token in shared preferences for persistent storage
        page.client_storage.set("auth_token", encrypred_jwt)

        # Set the token in session for current session usage
        page.session.set("auth_token", bearer.access_token)

        # Set user data to currently logged in user
        # adapter = TypeAdapter(UserResponse)

        current_user = get_current_user(page)

        page.session.set("user_id", current_user.id)
        page.session.set("email", current_user.email)
        page.session.set("username",current_user.username)
        page.session.set("firstname",current_user.first_name)
        page.session.set("lastname", current_user.last_name)


    except Exception as e:
        raise FailedToLoginException(f"Login failed: {e}")
    

    

