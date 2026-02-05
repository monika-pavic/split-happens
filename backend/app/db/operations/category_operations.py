from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.categories import Category
from exceptions import DatabaseOperationException, FailedToGetCategoriesException
from models import InternalCategory
from models.custom_types import CategoryType


class CategoryOperations:

    @staticmethod
    def _to_internal_category(category: Category) -> InternalCategory:
        try:
            return InternalCategory(name=CategoryType(category.name))
        except Exception as e:
            raise DatabaseOperationException(
                f"Invalid category value in database: {category.name}"
            ) from e

    @staticmethod
    def get_category_by_name(db: Session, category: CategoryType) -> InternalCategory | None:
        try:
            row = db.execute(
                select(Category).where(Category.name == category.value)
            ).scalar_one_or_none()
            if row is None:
                return None
            return CategoryOperations._to_internal_category(row)
        except Exception as e:
            raise DatabaseOperationException("Failed to get category by name") from e

    @staticmethod
    def get_category_id_by_name(db: Session, category: CategoryType) -> int | None:
        try:
            category_id = db.execute(
                select(Category.id).where(Category.name == category.value)
            ).scalar_one_or_none()
            return int(category_id) if category_id is not None else None
        except Exception as e:
            raise DatabaseOperationException("Failed to resolve category id") from e

    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> InternalCategory | None:
        try:
            category = db.execute(select(Category).where(Category.id == category_id)).scalar_one_or_none()
            if category is None:
                return None
            return CategoryOperations._to_internal_category(category)
        except Exception as e:
            raise DatabaseOperationException("Failed to get category by id") from e

    @staticmethod
    def get_all_categories(db: Session) -> list[InternalCategory]:
        try:
            categories: list[Category] = list(db.execute(select(Category)).scalars().all())
            if categories is None:
                raise FailedToGetCategoriesException("Failed to retrieve categories from database")
            return [CategoryOperations._to_internal_category(c) for c in categories]
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e