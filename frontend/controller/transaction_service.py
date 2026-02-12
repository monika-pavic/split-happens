from models.transaction_model import *
from models.custom_types import CategoryType
import httpx
from pydantic import TypeAdapter
import flet as ft

# We need: 
# def create_new_transaction
# get_transactions (of user of group??)

# wir geben mit: purpose (name), date, amount, category,??? warum doch wieder id?
def create_new_transaction(page: ft.Page,
                            date: datetime,
                            purpose: str,
                            amount: Decimal,
                            category_name: str)-> TransactionResponse | None:

    
    category_mapping = {
        "food": 1,
        "groceries": 2,
        "transport": 3,
        "travel": 4,
        "activities": 5,
        "shopping": 6,
        "bills": 7,
        "other": 8
    }

    category_id = category_mapping.get(category_name, 8)
    
    url = "http://127.0.0.1:8000/api/v1/transactions/"

    mytransaction = TransactionCreate(
        date=datetime,
        purpose=str,
        amount=Decimal,
        category_id=category_id
    )

    headers = {"Authorization": f"Bearer {page.session.get('auth_token')}"}

    try:
        response = httpx.post(url, headers=headers, json=mytransaction.model_dump())
        response.raise_for_status()
        
        adapter = TypeAdapter(TransactionResponse)
        transaction = adapter.validate_python(response.json())

        return transaction.purpose
    
    except httpx.HTTPStatusError as e:
        print("Backend returned error:", e.response.text)
        