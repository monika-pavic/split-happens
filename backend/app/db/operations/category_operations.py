from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from sqlalchemy import func, select

from app.db.schemas.categories import Category
from app.exceptions import DatabaseOperationException, FailedToGetCategoriesException


class CategoryOperations:
    """Database operations for categories (read-only, no create/update/delete)."""

    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)

    # ========================================================================
    # GET Operations
    # ========================================================================

    def get_all_categories(self) -> list[Category]:
        try:
            categories = self.db.execute(select(Category)).scalars().all()
            if categories is None:  # defensive
                raise FailedToGetCategoriesException(
                    "Failed to retrieve categories"
                )
            return list(categories)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    def get_category_by_id(self, category_id: int) -> Category | None:
        try:
            return self.db.execute(
                select(Category).where(Category.id == category_id)
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to get category by id") from e

    def get_category_by_name(self, name: str) -> Category | None:
        """
        Get category by name, case-insensitive using SQL func.lower().
        User might send 'Food', 'food', 'FOOD' — all should match the same category.
        """
        try:
            return self.db.execute(
                select(Category).where(func.lower(Category.name) == name.lower())
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to get category by name") from e