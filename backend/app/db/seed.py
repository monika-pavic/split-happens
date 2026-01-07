from __future__ import annotations
from typing import List
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.schemas.categories import Category
from db.schemas.groups import Group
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

