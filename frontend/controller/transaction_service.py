from models.transaction_model import TransactionCreate, TransactionResponse
from models.custom_types import CategoryType
import httpx
from pydantic import TypeAdapter
import flet as ft
from datetime import datetime
from decimal import Decimal
from core.settings import AppConfig

# We need: 
# def create_new_transaction
# get_transactions (of user of group??)

# wir geben mit: purpose (name), date, amount, category,??? warum doch wieder id?
def create_new_transaction(page: ft.Page,
                           date: datetime,
                           purpose: str,
                           amount: Decimal,
                           category: CategoryType,
                           payer_id: int,
                           group_id: int,
                           participants: list[int])-> TransactionResponse | None:

    API_BASE_URL = AppConfig.BACKEND_URL
    url = f"{API_BASE_URL}/transactions/"

    mytransaction = TransactionCreate(
        date=date,
        purpose=purpose,
        amount=amount,
        category=category,
        payer_id=payer_id,
        group_id=group_id,
        participants=participants,
    )

    headers = {
        "Authorization": f"Bearer {page.session.get('auth_token')}"
    }

    try:
        response = httpx.post(
            url,
            headers=headers,
            json=mytransaction.model_dump(),
            timeout=10,
        )
        response.raise_for_status()

        adapter = TypeAdapter(TransactionResponse)
        transaction = adapter.validate_python(response.json())

        return transaction

    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
        return None