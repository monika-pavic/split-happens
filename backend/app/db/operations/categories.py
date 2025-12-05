from sqlalchemy.orm import Session
from sqlalchemy import select

from backend.app.db.schemas.categories import Category
from backend.app.models.categories import CategoryCreate


def list_categories(db:Session):
    return db.execute(select(Category)).scalars().all()

def get_category_by_id(db: Session, category_id: int):
    return db.execute(select(Category).where(Category.id == category_id)).scalar_one_or_none()

def create_new_category(db: Session, category_data: CategoryCreate):
    new_category = Category
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category