from models.token_model import BearerToken, AccessToken
from models.user_model import UserCreate, UserResponse
from core.exceptions import FailedToLoginException
import httpx
from pydantic import TypeAdapter
from core.settings import get_config
from flet.security import encrypt, decrypt
import flet as ft
from controller.user_service import get_current_user


cfg = get_config()
secret_key = cfg.FLET_SECRET_KEY


# ==========================================================
# REFRESH TOKEN
# ==========================================================
def refresh_token(page: ft.Page) -> bool:
    encrypted_token = page.client_storage.get("refresh_token")
    if encrypted_token is None:
        print("[REFRESH] No refresh_token in client_storage")
        return False

    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/auth/refresh"
    print("[REFRESH] URL:", url)

    try:
        decrypted_token = decrypt(encrypted_token, secret_key)

        response = httpx.post(
            url,
            headers={"Authorization": f"Bearer {decrypted_token}"},
            timeout=8,
        )

        print("[REFRESH] STATUS:", response.status_code)
        print("[REFRESH] BODY:", response.text)

        if response.status_code != 200:
            page.client_storage.remove("refresh_token")
            return False

        adapter = TypeAdapter(AccessToken)
        token: AccessToken = adapter.validate_python(response.json())

        page.session.set("auth_token", token.access_token)
        current_user = get_current_user(page)
        if current_user is None:
            raise FailedToLoginException(
                "Failed to retrieve user information after login."
            )

        page.session.set("user_id", current_user.id)
        page.session.set("email", current_user.email)
        page.session.set("username", current_user.username)
        page.session.set("firstname", current_user.first_name)
        page.session.set("lastname", current_user.last_name)
        return True

    except Exception as e:
        print("[REFRESH] FAILED:", repr(e))
        page.client_storage.remove("refresh_token")
        return False


# ==========================================================
# LOGIN
# ==========================================================
def login(page, email: str, password: str):
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/auth/login"
    print("[LOGIN] URL:", url)
    print("[LOGIN] email:", email)

    response = httpx.post(
        url,
        data={"username": email, "password": password},
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        timeout=8,
    )

    print("[LOGIN] STATUS:", response.status_code)
    print("[LOGIN] BODY:", response.text)

    try:
        response.raise_for_status()
    except httpx.HTTPStatusError:
        raise FailedToLoginException("Invalid email or password.")

    if response.status_code != 200:
        raise FailedToLoginException(
            f"Login failed: {response.status_code} - {response.text}"
        )

    try:
        adapter = TypeAdapter(BearerToken)
        bearer: BearerToken = adapter.validate_python(response.json())

        encrypted_refresh_token: str = encrypt(bearer.refresh_token, secret_key)
        page.client_storage.set("refresh_token", encrypted_refresh_token)

        page.session.set("auth_token", bearer.access_token)

        current_user = get_current_user(page)
        if current_user is None:
            raise FailedToLoginException(
                "Failed to retrieve user information after login."
            )

        page.session.set("user_id", current_user.id)
        page.session.set("email", current_user.email)
        page.session.set("username", current_user.username)
        page.session.set("firstname", current_user.first_name)
        page.session.set("lastname", current_user.last_name)

    except Exception as e:
        raise FailedToLoginException(f"Login failed: {e}")


def register_user(page: ft.Page, user: UserCreate) -> UserResponse:
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/auth/register"

    # model_dump liefert password als Password(...) -> NICHT JSON-serialisierbar
    payload = user.model_dump()
    payload["password"] = str(user.password)  # <-- FIX: in String umwandeln

    print("[REGISTER] URL:", url)
    print("[REGISTER] PAYLOAD:", payload)

    try:
        response = httpx.post(
            url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=8,
        )
    except Exception as e:
        print("[REGISTER] REQUEST FAILED:", repr(e))
        raise Exception(f"Backend not reachable / request failed: {e}")

    print("[REGISTER] STATUS:", response.status_code)
    print("[REGISTER] BODY:", response.text)

    if response.status_code == 409:
        raise Exception("User with this email already exists.")

    if response.status_code >= 400:
        raise Exception(f"Register failed: {response.status_code} - {response.text}")

    adapter = TypeAdapter(UserResponse)
    return adapter.validate_python(response.json())
