from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from pydantic import ValidationError as PydanticValidationError

from app.db.operations.category_operations import CategoryOperations
from app.models import CategoryResponse
from app.exceptions import FailedToGetCategoriesException, CategoryNotFoundException


class CategoryService:
    """Category read-only operations layer.
    - Wraps CategoryOperations with Pydantic validation
    - No create/update/delete operations (reference data)
    """

    def __init__(
        self,
        db: Session,
        categories: CategoryOperations | None = None,
        logger: Logger | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.categories = categories or CategoryOperations(db, logger=self.logger)

    # ========================================================================
    # GET Operations
    # ========================================================================

    def get_all_categories(self) -> list[CategoryResponse]:
        """Fetch all categories from database with validation."""
        """Fetch all categories from database with validation."""
        database_categories = self.categories.get_all_categories()
        try:
            return [
                CategoryResponse.model_validate(c, from_attributes=True)
                for c in database_categories
            ]
        except PydanticValidationError as e:
            raise FailedToGetCategoriesException("Failed to convert database categories to pydantic model") from e

    def get_category_by_id(self, category_id: int) -> CategoryResponse:
        """Fetch category by ID with validation."""
        database_category = self.categories.get_category_by_id(category_id)

        if not database_category:
            raise CategoryNotFoundException(
                f"Category with id {category_id} not found"
            )

        try:
            return CategoryResponse.model_validate(
                database_category,
                from_attributes=True,
            )
        except PydanticValidationError as e:
            raise FailedToGetCategoriesException(
                "Failed to convert database category to pydantic model"
            ) from e

