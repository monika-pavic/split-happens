from sqlalchemy.orm import Session
from db.operations import CategoryOperations
from models import CategoryResponse, InternalCategory
from exceptions import FailedToGetCategoriesException

class CategoryService:
    def __init__(self, db: Session, category_operations=CategoryOperations):
        self.db = db
        self.category_operations = category_operations

    def _internal_to_response(self, internal: InternalCategory) -> CategoryResponse:
        return CategoryResponse(name=internal.name)

    def get_all_categories(self) -> list[CategoryResponse]:
        try:
            categories: list[InternalCategory] = self.category_operations.get_all_categories(
                self.db
            )
            return [self._internal_to_response(c) for c in categories]
        except Exception as e:
            raise FailedToGetCategoriesException("Failed to retrieve categories") from e
    
