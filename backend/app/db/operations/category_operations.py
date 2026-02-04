from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.categories import Category
from exceptions import DatabaseOperationException, FailedToGetCategoriesException
from models import CategoryResponse


class CategoryOperations:

    @staticmethod
    def _to_category_response(category: Category) -> CategoryResponse:
        return CategoryResponse.model_validate(category)

    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> CategoryResponse | None:
        try:
            category = db.execute(select(Category).where(Category.id == category_id)).scalar_one_or_none()
            if category is None:
                return None
            return CategoryOperations._to_category_response(category)
        except Exception as e:
            raise DatabaseOperationException("Failed to get category by id") from e

    @staticmethod
    def get_all_categories(db: Session) -> list[CategoryResponse]:
        try:
            categories: list[Category] = list(db.execute(select(Category)).scalars().all())
            if categories is None:
                raise FailedToGetCategoriesException("Failed to retrieve categories from database")
            return [CategoryOperations._to_category_response(c) for c in categories]
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e