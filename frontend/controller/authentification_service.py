from models.token_model import BearerToken, TokenPayload
from core.exceptions import FailedToLoginException
import httpx
from pydantic import TypeAdapter
from core.settings import get_config
from datetime import datetime
from flet.security import encrypt, decrypt



cfg = get_config()
secret_key = cfg.FLET_SECRET_KEY


def _current_token_not_expired(page) -> bool:
    encrypted_token = page.shared_preferences.get("auth_token", None)
    if not encrypted_token:
        return False

    try:
        decrypted_token = decrypt(encrypted_token, secret_key)
        if not decrypted_token:
            return False
        
        parsed_token = TokenPayload.model_validate_json(decrypted_token)
        if parsed_token.exp is None:
            return False
        if datetime.fromtimestamp(parsed_token.exp) < datetime.now():
            return False
        
        return True
    except Exception as e:
        print(f"Token decryption failed: {e}")
        return False


def check_current_token(page) -> bool:
    if _current_token_not_expired(page):
        url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/users/me"
        encrypted_token = page.shared_preferences.get("auth_token", None)
        decrypted_token = decrypt(encrypted_token, secret_key)
        headers = {"Authorization": f"Bearer {decrypted_token}"}
        try:
            response = httpx.get(url, headers=headers)
            response.raise_for_status()
            if response.status_code == 200:
                page.session.set("auth_token", decrypted_token)
                return True
        except Exception as e:
            print(f"Token validation request failed: {e}")
    return False


def login(page, email: str, password: str):

    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/auth/login"
    # Send login request url form encoded data
    response = httpx.post(
        url,
        data={"username": email, "password": password},
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    response.raise_for_status()

    if response.status_code != 200:
        raise FailedToLoginException(f"Login failed: {response.status_code} - {response.text}")
    try:
        token = TypeAdapter(BearerToken)
        bearer: BearerToken = token.validate_python(response.json())
        print(f"Received token: {bearer.access_token}")
        encrypred_jwt = encrypt(bearer.access_token, secret_key)
        # Set the encrypted token in shared preferences for persistent storage
        page.shared_preferences.set("auth_token", encrypred_jwt)
        # Set the token in session for current session usage
        page.session.set("auth_token", bearer.access_token)
    except Exception as e:
        raise FailedToLoginException(f"Login failed: {e}")
    
    return True

    

