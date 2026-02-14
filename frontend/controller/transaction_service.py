from __future__ import annotations

import httpx
import flet as ft
from pydantic import TypeAdapter

from core.settings import get_config
from models.transaction_model import TransactionResponse

cfg = get_config()


def _auth_headers(page: ft.Page) -> dict:
    token = page.session.get("auth_token")
    return {"Authorization": f"Bearer {token}"} if token else {}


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
