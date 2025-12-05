from sqlalchemy.orm import Session
from sqlalchemy import select

from backend.app.db.schemas.users import User
from backend.app.models.users import UserCreate


def list_users(db:Session):
    return db.execute(select(User)).scalars().all()

def get_user_by_id(db: Session, user_id: int):
    return db.execute(select(User).where(User.id == user_id)).scalar_one_or_none()

def create_new_user(db: Session, user_data: UserCreate):
     new_user = User(
         name = user_data.name,
         email = user_data.email,
         password = user_data.password
     )
     
     db.add(new_user)
     db.commit()
     db.refresh(new_user)
     return new_user

def update_existing_user(db: Session, user_id: int, user_data: UserCreate):
    user = get_user_by_id(db, user_id)
    if not user:
        return None
    
    User.password = user_data.password
    user.name = user_data.name
   
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: int):
    user = get_user_by_id(db, user_id)
    if not user:
        return False

    db.delete(user)
    db.commit()
    return True