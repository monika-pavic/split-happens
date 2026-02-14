from models.transaction_model import TransactionCreate, TransactionResponse
from models.custom_types import CategoryType
import httpx
from pydantic import TypeAdapter
import flet as ft
from datetime import datetime
from decimal import Decimal
from core.settings import get_config

cfg = get_config()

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
                           participants: list[str]
                           )-> TransactionResponse | None:


    url = f"{cfg.BACKEND_URL}{cfg.API_VERSION_PATH}/transactions/"

    BACKEND_URL="http://localhost:8000"
    API_VERSION_PATH="/api/v1"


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

    headers = {
        "Authorization": f"Bearer {page.session.get('auth_token')}"
    }

    response = httpx.post(
            url,
            headers=headers,
            json=new_transaction.model_dump(mode='json'))
    print(response)
    response.raise_for_status()
    print(response.json())

    adapter = TypeAdapter(TransactionResponse)
    transaction = adapter.validate_python(response.json())
    print(transaction)

    return transaction
