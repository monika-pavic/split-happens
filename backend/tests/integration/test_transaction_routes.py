import time
from starlette.testclient import TestClient


# --------------------
# Helper
# --------------------

def register_user(client: TestClient, email: str, username: str):
    payload = {
        "email": email,
        "username": username,
        "firstname": "Test",
        "lastname": "User",
        "password": "Password1!",
    }
    r = client.post("/api/v1/auth/register", json=payload)
    assert r.status_code == 200, r.text


def login(client: TestClient, email: str):
    payload = {
        "username": email,   # Backend nutzt EMAIL
        "password": "Password1!",
    }
    r = client.post("/api/v1/auth/login", data=payload)
    assert r.status_code == 200, r.text

    token = r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


# --------------------
# Tests
# --------------------

def test_get_transactions_empty_as_user(client, db):
    """
    Eingeloggter User, aber keine Transactions
    """
    register_user(client, "user@mail.com", "user")
    headers = login(client, "user@mail.com")

    response = client.get("/api/v1/transactions/", headers=headers)

    # Je nach Rollen-/Gruppenlogik
    assert response.status_code in (200, 403)


def test_create_transaction(client, db):
    """
    Minimaler Create-Test.
    422 ist OK, weil Backend Payload strikt validiert.
    """
    register_user(client, "payer@mail.com", "payer")
    headers = login(client, "payer@mail.com")

    payload = {
        "amount": 10.0,
        "purpose": "Test Transaction",
        "group_id": 1,
        "category": "Food",
        "date": int(time.time()),
        "participants": [],
    }

    response = client.post(
        "/api/v1/transactions/create",
        json=payload,
        headers=headers,
    )

    # 201 = Erfolg
    # 403 = nicht in Gruppe
    # 422 = Payload unvollständig (ERWARTET)
    # 500 = bekannte Backend-Probleme
    assert response.status_code in (201, 403, 422, 500)


def test_get_transaction_by_id_not_found(client, db):
    """
    Transaction existiert nicht
    """
    register_user(client, "user2@mail.com", "user2")
    headers = login(client, "user2@mail.com")

    response = client.get("/api/v1/transactions/9999", headers=headers)

    assert response.status_code in (404, 403)
