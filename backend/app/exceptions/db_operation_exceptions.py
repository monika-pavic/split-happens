from __future__ import annotations

from typing import Any

from .base_exceptions import DatabaseException


class DatabaseOperationException(DatabaseException):
    """Raised when a database operation fails."""


class IntegrityViolation(DatabaseOperationException):
    """Raised when a database constraint is violated."""


class EntityNotFound(DatabaseOperationException):
    """Raised when an entity is not found in the database."""

    def __init__(
        self,
        entity: str,
        identifier: Any | None = None,
        message: str | None = None,
    ) -> None:
        self.entity = entity
        self.identifier = identifier
        super().__init__(message or self._default_message())

    def _default_message(self) -> str:
        if self.identifier is None:
            return f"{self.entity} not found"
        return f"{self.entity} not found: {self.identifier}"

class FailedToGetDebitsException(DatabaseOperationException):
     """Raised when fetching debits from the database fails."""
     pass

class FailedToConvertDebitsException(DatabaseOperationException):
    """Raised when fetching debit from database fails"""
    pass

class FailedToGetUsersException(DatabaseOperationException):
    """Raised when fetching users from the database fails."""
    pass

class FailedToGetCategoriesException(DatabaseOperationException):
    """Raised when fetching catgegories from the database fails."""
    pass

class FailedToGetTransactionsException(DatabaseOperationException):
    """Raised when fetching categories from the database fails."""
    pass

class CategoryNotFoundException(EntityNotFound):
    """Raised when a category is not found in the database"""

    def __init__(self, message: str | None = None):
        super().__init__(entity="Category", message=message)

class TransactionNotFoundException(EntityNotFound):
    """Raised when a transaction is not found in the database"""

    def __init__(self, message: str | None = None):
        super().__init__(entity="Transaction", message=message)

