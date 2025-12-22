from __future__ import annotations
from typing import List
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.schemas.categories import Category
from datetime import datetime
from decimal import Decimal
from db.schemas.transactions import Transaction


DEFAULT_CATEGORIES = [
    ("Food"),
    ("Transport"),
    ("Groceries"),
    ("Entertainment"),
    ("Utilities"),
    ("Health"),
    ("Shopping"),
    ("Travel"),
    ("Bills"),
    ("Rent"),
]
DEFAULT_TRANSACTIONS = [
    {
        "purpose": "Test Dinner",
        "amount": Decimal("42.50"),
        "user_id": 1,
        "category_name": "Food",
    },

]
def seed_transactions(db: Session) -> None:
    # nicht doppelt anlegen
    if db.execute(select(Transaction.id)).first():
        return

    categories = {
        c.name.lower(): c.id
        for c in db.execute(select(Category)).scalars().all()
    }

    to_create: list[Transaction] = []

    for data in DEFAULT_TRANSACTIONS:
        category_id = categories.get(data["category_name"].lower())
        if not category_id:
            continue

        to_create.append(
            Transaction(
                purpose=data["purpose"],
                amount=data["amount"],
                datum=datetime.now(),
                user_id=data["user_id"],
                category_id=category_id,
            )
        )

    if to_create:
        db.add_all(to_create)
        db.commit()

def seed_database(db: Session) -> None | Exception:
    """Ensure the default expense categories exist"""
    # Check for existing categories by lowercase name
    existing = db.execute(
        select(Category.name)
    ).all()

    existing_names = {row.name.lower() for row in existing if row.name}

    to_create: List[Category] = []
    for name in DEFAULT_CATEGORIES:
        if name.lower() in existing_names:
            continue
        to_create.append(Category(name=name))

    if to_create:
        try:
            db.add_all(to_create)
            db.flush()
            db.commit()
        except Exception as e:
            db.rollback()
            raise e
    seed_transactions(db)


