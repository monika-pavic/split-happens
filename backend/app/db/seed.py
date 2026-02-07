from __future__ import annotations
from typing import List
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.schemas.categories import Category
from db.schemas.groups import Group
from db.schemas.roles import Role
from db.schemas.users import User
from models.custom_types import CategoryType, UserRole
import bcrypt


DEFAULT_CATEGORIES = [cat for cat in CategoryType]

DEFAULT_ROLES = [ role for role in UserRole]


def __seed_categories(db: Session) -> None:
    """Ensure the default expense categories exist"""
    # Check for existing categories by lowercase name
    existing = db.execute(
        select(Category.name)
    ).all()

    existing_names = {row.name.lower() for row in existing if row.name}

    to_create: List[Category] = []
    for name in DEFAULT_CATEGORIES:
        if name.value.lower() in existing_names:
            continue
        to_create.append(Category(name=name.value))

    if to_create:
        try:
            db.add_all(to_create)
            db.flush()
            db.commit()
        except Exception as e:
            db.rollback()
            raise e

def __seed_roles(db: Session) -> None:
    """Ensure the default roles exist"""
    existing = db.execute(select(Role.id, Role.name)).all()
    existing_ids = {row.id for row in existing if row.id is not None}
    existing_names = {row.name.lower() for row in existing if row.name}

    to_create: List[Role] = []
    for role in UserRole:
        role_id = int(role.value)
        role_name = role.name.lower()
        if role_id in existing_ids or role_name in existing_names:
            continue
        to_create.append(Role(id=role_id, name=role_name))

    if to_create:
        try:
            db.add_all(to_create)
            db.flush()
            db.commit()
        except Exception as e:
            db.rollback()
            raise e


def __seed_users(db: Session) -> None:
    # Abbrechen, wenn bereits User existieren
    if db.execute(select(User.id)).first():
        return

    # Rollen holen
    #roles = db.execute(select(Role)).scalars().all()

    def hash_pw(raw: str) -> str:
        return bcrypt.hashpw(
            raw.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

    users = [
        User(
            username="admin",
            email="admin@example.com",
            password=hash_pw("admin123"),
            first_name="Admin",
            last_name="User",
            role_id=UserRole.ADMIN.value,
            is_active=True,
        ),
        User(
            username="john_doe",
            email="john@example.com",
            password=hash_pw("password123"),
            first_name="John",
            last_name="Doe",
            role_id=UserRole.USER.value,
            is_active=True,

        ),
        User(
            username="jane_doe",
            email="jane@example.com",
            password=hash_pw("password123"),
            first_name="Jane",
            last_name="Doe",
            role_id=UserRole.USER.value,
            is_active=True,

        ),
        User(
            username="max_mustermann",
            email="max@example.com",
            password=hash_pw("password123"),
            first_name="Max",
            last_name="Mustermann",
            role_id=UserRole.USER.value,
            is_active=True,

        ),
        User(
            username="erika_mustermann",
            email="erika@example.com",
            password=hash_pw("password123"),
            first_name="Erika",
            last_name="Mustermann",
            role_id=UserRole.USER.value,
            is_active=True,
        ),
        User(
            username="paul_smith",
            email="paul@example.com",
            password=hash_pw("password123"),
            first_name="Paul",
            last_name="Smith",
            role_id=UserRole.USER.value,
            is_active=True,
        ),
    ]

    try:
        db.add_all(users)
        db.commit()
    except Exception as e:
        db.rollback()
        raise e


def __seed_groups(db: Session) -> None:
    if db.execute(select(Group.id)).first():
        return

    def hash_pw(raw: str) -> str:
        return bcrypt.hashpw(
            raw.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

    users = db.execute(select(User)).scalars().all()
    user_map = {u.username: u for u in users}

    group1_members = [
        user_map["admin"],
        user_map["john_doe"],
        user_map["jane_doe"],
    ]

    group2_members = [
        user_map["max_mustermann"],
        user_map["erika_mustermann"],
        user_map["paul_smith"],
    ]

    groups = [
        Group(
            title="Family Expenses",
            password=hash_pw("family123"),
            group_members=group1_members,
            group_admins=[user_map["admin"]],
            transaction_group=[],
        ),
        Group(
            title="Friends Trip",
            password=hash_pw("trip123"),
            group_members=group2_members,
            group_admins=[user_map["max_mustermann"]],
            transaction_group=[],
        ),
    ]

    try:
        db.add_all(groups)
        db.commit()
    except Exception as e:
        db.rollback()
        raise e


def seed_database(db: Session) -> None:
    __seed_categories(db)
    __seed_roles(db)
    __seed_users(db)
    __seed_groups(db)