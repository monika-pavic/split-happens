from sqlalchemy.orm import Session
from sqlalchemy import func, select
from db.schemas.categories import Category
from exceptions import DatabaseOperationException, FailedToGetCategoriesException


class CategoryOperations:
    def __init__(self, db: Session):
        self.db = db

    def get_category_by_id(self, category_id: int) -> Category | None:
        try:
            return self.db.execute(
                select(Category).where(Category.id == category_id)
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to get category by id") from e

    def get_category_by_name(self, name: str) -> Category | None:
        try:
            return self.db.execute(
                select(Category).where(func.lower(Category.name) == name.lower())
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to get category by name") from e

    def get_all_categories(self) -> list[Category]:
        try:
            categories = self.db.execute(select(Category)).scalars().all()
            if categories is None:
                raise FailedToGetCategoriesException("Failed to retrieve categories from database")
            return list(categories)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e