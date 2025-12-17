from sqlalchemy.orm import Session
from db.operations import CategoryOperations
from models import CategoryResponse
from exceptions import FailedToConvertCategoriesException, CategoryNotFoundException
from pydantic import ValidationError as PydanticValidationError

class CategoryService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_categories(self) -> list[CategoryResponse]:
        database_categories = CategoryOperations.get_all_categories(self.db)
        try:
            # Convert database category objects to pydantic models
            categories: list[CategoryResponse] = [CategoryResponse.from_orm(c) for c in database_categories]
        except PydanticValidationError as e:
            raise FailedToConvertCategoriesException("Failed to convert database categories to pydantic model") from e

        return categories
    

    def get_category_by_id(self, category_id: int) -> CategoryResponse:
        database_category = CategoryOperations.get_category_by_id(
            self.db, category_id
        )

        if not database_category:
            raise CategoryNotFoundException(
                f"Category with id {category_id} not found"
            )

        try:
            return CategoryResponse.from_orm(database_category)
        except PydanticValidationError as e:
            raise FailedToConvertCategoriesException(
                "Failed to convert database category to pydantic model"
            ) from e

