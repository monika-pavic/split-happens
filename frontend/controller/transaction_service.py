from __future__ import annotations
from models.transaction_model import TransactionCreate, TransactionResponse
from models.custom_types import CategoryType
import httpx
from pydantic import TypeAdapter
import flet as ft
from datetime import datetime
from decimal import Decimal
from core.settings import get_config


cfg = get_config()


def _auth_headers(page: ft.Page) -> dict:
    token = page.session.get("auth_token")
    return {"Authorization": f"Bearer {token}"} if token else {}


def create_new_transaction(page: ft.Page,
                           date: datetime,
                           purpose: str,
                           amount: Decimal,
                           category: CategoryType,
                           payer_id: int,
                           group_id: int,
                           participants: list[str]
                           )-> TransactionResponse | None:


    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/transactions/"

    # BACKEND_URL="http://localhost:8000"
    # API_VERSION_PATH="/api/v1"


    new_transaction = TransactionCreate(
        date=date,
        purpose=purpose,
        amount=amount,
        category=category,
        payer_id=payer_id,
        group_id=group_id,
        participants=participants,
    )

    print("Ouh yeah")

    # headers = {
    #     "Authorization": f"Bearer {page.session.get('auth_token')}"
    # }

    response = httpx.post(
            url,
            headers=_auth_headers(page),
            json=new_transaction.model_dump(mode='json'))
    print(response)
    response.raise_for_status()
    print(response.json())

    adapter = TypeAdapter(TransactionResponse)
    transaction = adapter.validate_python(response.json())
    print(transaction)

    return transaction



def get_group_transactions(page: ft.Page, group_id: int) -> list[TransactionResponse]:
    """
    Minimal service for GroupExpenseView:
    - calls GET /transactions/
    - returns only transactions of given group_id
    - backend may return 404 when empty -> []
    """
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/transactions/"

    r = httpx.get(
        url,
        headers=_auth_headers(page),
        timeout=20,
        follow_redirects=True,
    )

    # Backend gibt 404 wenn leer -> als [] behandeln
    if r.status_code == 404:
        return []

    if r.status_code >= 400:
        try:
            detail = r.json()
        except Exception:
            detail = r.text
        raise RuntimeError(f"{r.status_code} backend error: {detail}")

    adapter = TypeAdapter(list[TransactionResponse])
    txs = adapter.validate_python(r.json())

    gid = int(group_id)
    return [t for t in txs if getattr(getattr(t, "group", None), "id", None) == gid]
