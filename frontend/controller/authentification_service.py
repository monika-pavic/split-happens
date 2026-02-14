from models.token_model import BearerToken, AccessToken #, TokenPayload
from models.user_model import *
from core.exceptions import FailedToLoginException
import httpx
from pydantic import TypeAdapter
from core.settings import get_config
from flet.security import encrypt, decrypt
import flet as ft
from controller.user_service import get_current_user



cfg = get_config()
secret_key = cfg.FLET_SECRET_KEY



def refresh_token(page: ft.Page) -> bool:
    encrypted_token = page.client_storage.get("refresh_token")
    if encrypted_token is None:
        return False
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/auth/refresh"
    try:
        decrypted_token = decrypt(encrypted_token, secret_key)
        response = httpx.post(url, headers={"Authorization": f"Bearer {decrypted_token}"})
        if response.status_code != 200:
            page.client_storage.remove("refresh_token")
            return False
        
        auth_token = TypeAdapter(AccessToken)
        token: AccessToken = auth_token.validate_python(response.json()) 

        decrypted_token = decrypt(encrypted_token, secret_key)
        page.session.set("auth_token", token.access_token)
        return True
    except Exception:
        page.client_storage.remove("refresh_token")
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
        encrypred_refresh_token: str = encrypt(bearer.refresh_token, secret_key)
        # Set the encrypted token in shared preferences for persistent storage
        page.client_storage.set("refresh_token", encrypred_refresh_token)

        # Set the token in session for current session usage
        page.session.set("auth_token", bearer.access_token)

        # Validate token and get user info, then set it in session
        current_user = get_current_user(page)
        if current_user is None:
            raise FailedToLoginException("Failed to retrieve user information after login.")
        page.session.set("user_id", current_user.id)
        page.session.set("email", current_user.email)
        page.session.set("username",current_user.username)
        page.session.set("firstname",current_user.first_name)
        page.session.set("lastname", current_user.last_name)


    except Exception as e:
        raise FailedToLoginException(f"Login failed: {e}")
    

    

