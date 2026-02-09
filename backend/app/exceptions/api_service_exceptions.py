from __future__ import annotations

from .base_exceptions import ServiceException


class APIServiceException(ServiceException):
    """Base exception for service-layer errors."""

class DebitNotFoundException(APIServiceException):
    """Raised when debit with given data isn't found"""
    pass

class UserNotFoundException(APIServiceException):
    """Raised when user with given data isn't found"""
    pass

class FailedToGetGroupsException(APIServiceException):
     """Raised when fetching groups from the database fails."""
     pass

class GroupNotFoundException(APIServiceException):
    """Raised when fetching groups from the database fails."""
    pass

class UserAlreadyExistsException(APIServiceException):
    """Raised when user with given data already exists."""
    pass

class ForbiddenOperationException(APIServiceException):
    """Raised when ua user tries to do a forbidden operation"""
    pass

class InvalidGroupOperationException(APIServiceException):
    """Raised when ua user tries to do a forbidden operation in context of a group"""
    pass

class InvalidUserException(APIServiceException):
    """Raised when a user with given data is invalid, e.g. email not found or user is inactive"""
    pass
