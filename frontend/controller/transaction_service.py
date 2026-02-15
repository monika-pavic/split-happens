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


async def create_new_transaction(
    page: ft.Page,
    date: datetime,
    purpose: str,
    amount: Decimal,
    category: CategoryType,
    payer_id: int,
    group_id: int,
    participants: list[str],
) -> TransactionResponse | None:

    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/transactions/create"

    new_transaction = TransactionCreate(
        date=date,
        purpose=purpose,
        amount=amount,
        category=category,
        payer_id=payer_id,
        group_id=group_id,
        participants=participants,
    )

    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.post(
                url,
                headers=_auth_headers(page),
                json=new_transaction.model_dump(mode="json"),
            )

        if response.status_code >= 400:
            raise RuntimeError(response.text)

        adapter = TypeAdapter(TransactionResponse)
        return adapter.validate_python(response.json())

    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
    except Exception as e:
        print("Creating transaction failed:", e)

    return None




def get_group_transactions(page: ft.Page, group_id: int) -> list[TransactionResponse]:
    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/transactions/group/{group_id}"

    r = httpx.get(
        url,
        headers=_auth_headers(page),
        timeout=20,
    )

    if r.status_code == 404:
        return []

    if r.status_code >= 400:
        try:
            detail = r.json()
        except Exception:
            detail = r.text
        raise RuntimeError(f"{r.status_code} backend error: {detail}")

    adapter = TypeAdapter(list[TransactionResponse])
    return adapter.validate_python(r.json())

