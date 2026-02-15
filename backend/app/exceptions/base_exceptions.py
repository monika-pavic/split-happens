from __future__ import annotations


class AppException(Exception):
    """Base class for all custom application exceptions."""


class ServiceException(AppException):
    """Raised for errors in the service layer."""


class DatabaseException(AppException):
    """Raised for errors in the database/operations layer."""


class AuthenticationError(AppException):
    """Raised for authentication/authorization errors."""
