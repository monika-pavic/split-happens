from sqlalchemy.orm import Session
from db.operations import CategoryOperations
from models import CategoryBase
from exceptions import FailedToConvertCategoriesException
from pydantic import ValidationError as PydanticValidationError

class CategoryService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_categories(self) -> list[CategoryBase]:
        database_categories = CategoryOperations.get_all_categories(self.db)
        try:
            # Convert database category objects to pydantic models
            categories: list[CategoryBase] = [CategoryBase.from_orm(c) for c in database_categories]
        except PydanticValidationError as e:
            raise FailedToConvertCategoriesException("Failed to convert database categories to pydantic model") from e

        return categories

