from sqlalchemy.orm import Session
from sqlalchemy import select

from backend.app.db.schemas.groups import Group
from backend.app.db.schemas.transactions import Transaction
from backend.app.db.schemas.users import User
from backend.app.models.groups import GroupCreate


def list_groups(db:Session):
    return db.execute(select(Group)).scalars().all()

def get_group_by_id(db: Session, group_id: int):
    return db.execute(select(Group).where(Group.id == group_id)).scalar_one_or_none()

def create_new_group(db: Session, group_data: GroupCreate):
     new_group = Group(
         title = group_data.title,
         password = group_data.password
     )
     db.add(new_group)
     db.commit()
     db.refresh(new_group)
     return new_group

def update_existing_group(db: Session, group_id: int, group_data: GroupCreate):
    result = db.execute(select(Group).where(Group.id == group_id))
    group = result.scalar_one_or_none()

    if not group:
        return None  


    if group_data.title:
        group.title = group_data.title

    if group_data.password:
        group.password = group_data.password


    if group_data.member_ids is not None:
        result = db.execute(select(User).where(User.id.in_(group_data.member_ids)))
        users = result.scalars().all()
        group.group_members = users


    if group_data.transaction_ids is not None:
        result = db.execute(select(Transaction).where(Transaction.id.in_(group_data.transaction_ids)))
        transactions = result.scalars().all()
        group.transaction_group = transactions

    db.commit()
    db.refresh(group)
    return group


def delete_group(db: Session, group_id: int):
    group = get_group_by_id(db, group_id)
    if not group:
        return False

    db.delete(group)
    db.commit()
    return True