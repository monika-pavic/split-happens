from __future__ import annotations
from typing import List
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.schemas.categories import Category
from db.schemas.groups import Group
from db.schemas.group_membership import GroupMembership
from db.schemas.group_roles import GroupRole as GroupRoleDB
from db.schemas.roles import Role
from db.schemas.users import User
from models.custom_types import CategoryType, GroupRole, UserRole
import bcrypt
from core.settings import get_config
cfg = get_config()

DEFAULT_CATEGORIES = [category.value for category in CategoryType]
DEFAULT_ROLES = [role.value for role in UserRole]


DEFAULT_GROUP_ROLES = [
    (cfg.GROUP_ADMIN_ROLE_ID, GroupRole.GroupAdmin.value),
    (cfg.GROUP_MEMBER_ROLE_ID, GroupRole.GroupMember.value),
]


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


def __seed_group_roles(db: Session) -> None:
    """Ensure the default group roles exist (with stable IDs)."""
    existing = db.execute(select(GroupRoleDB.id, GroupRoleDB.name)).all()
    existing_ids = {row.id for row in existing}
    existing_names = {row.name for row in existing if row.name}

    roles: list[GroupRoleDB] = []
    for rid, name in DEFAULT_GROUP_ROLES:
        if rid in existing_ids or name in existing_names:
            continue
        roles.append(GroupRoleDB(id=rid, name=name))

    if not roles:
        return

    try:
        db.add_all(roles)
        db.flush()
        db.commit()
    except Exception as e:
        db.rollback()
        raise e


def __seed_users(db: Session) -> None:
    if db.execute(select(User.id)).first():
        return

    roles = db.execute(select(Role)).scalars().all()
    role_map = {role.name: role.id for role in roles}

    def hash_pw(raw: str) -> str:
        return bcrypt.hashpw(
            raw.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

    users = [
        User(
            username="admin",
            email="admin@example.com",
            password=hash_pw("Admin123!"),
            first_name="Admin",
            last_name="User",
            role_id=UserRole.ADMIN.value,
            is_active=True,
        ),
        User(
            username="jojo",
            email="johannes.fischer@example.com",
            password=hash_pw("Password123!"),
            first_name="Johannes",
            last_name="Fischer",
            role_id=role_map["user"],
            is_active=True,

        ),
        User(
            username="moni",
            email="monika.pavic@example.com",
            password=hash_pw("Password123!"),
            first_name="Monika",
            last_name="Pavic",
            role_id=role_map["user"],
            is_active=True,

        ),
        User(
            username="maya",
            email="maya.palmer@example.com",
            password=hash_pw("Password123!"),
            first_name="Maya",
            last_name="Palmer",
            role_id=role_map["user"],
            is_active=True,

        ),
        User(
            username="sonja",
            email="sonja.ebel@example.com",
            password=hash_pw("Password123!"),
            first_name="Sonja",
            last_name="Ebel",
            role_id=role_map["user"],
            is_active=True,
        ),
        User(
            username="poli",
            email="poli.dimo@example.com",
            password=hash_pw("Password123!"),
            first_name="Poli",
            last_name="Dimo",
            role_id=role_map["user"],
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
    user_map = {usr.username: usr for usr in users}

    group1_members = [
        user_map["admin"],
        user_map["jojo"],
        user_map["moni"],
    ]

    group2_members = [
        user_map["maya"],
        user_map["sonja"],
        user_map["poli"],
    ]

    groups = [
        Group(
            title="Brot Bres",
            group_members=[
                GroupMembership(
                    user=usr,
                    group_role_id=cfg.GROUP_ADMIN_ROLE_ID if usr.username == "admin" else cfg.GROUP_MEMBER_ROLE_ID,
                )
                for usr in group1_members
            ],
        ),
        Group(
            title="Friends",
            group_members=[
                GroupMembership(
                    user=usr,
                    group_role_id=cfg.GROUP_ADMIN_ROLE_ID if usr.username == "maya" else cfg.GROUP_MEMBER_ROLE_ID,
                )
                for usr in group2_members
            ],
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
    __seed_group_roles(db)
    __seed_users(db)
    __seed_groups(db)