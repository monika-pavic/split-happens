from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.categories import Category
from exceptions import DatabaseOperationException, FailedToGetCategoriesException


class CategoryOperations:
    @staticmethod
    def get_category_by_id(db: Session, category_id: int):
        return db.execute(select(Category).where(Category.id == category_id)).scalar_one_or_none()

    @staticmethod
    def get_all_categories(db: Session) -> list[Category]:
        try:
            categories: list[Category] = db.execute(select(Category)).scalars().all()
            if categories is None:
                raise FailedToGetCategoriesException("Failed to retrieve categories from database")
            return categories
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e