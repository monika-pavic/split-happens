from sqlalchemy.orm import Session
from db.operations import CategoryOperations
from models import CategoryResponse
from exceptions import FailedToGetCategoriesException, CategoryNotFoundException

class CategoryService:
    def __init__(self, db: Session, category_operations=CategoryOperations):
        self.db = db
        self.category_operations = category_operations

    def get_all_categories(self) -> list[CategoryResponse]:
        try:
            return self.category_operations.get_all_categories(self.db)
        except Exception as e:
            raise FailedToGetCategoriesException("Failed to retrieve categories") from e
    

    def get_category_by_id(self, category_id: int) -> CategoryResponse:
        database_category = self.category_operations.get_category_by_id(self.db, category_id)

        if not database_category:
            raise CategoryNotFoundException(
                f"Category with id {category_id} not found"
            )

        return database_category

