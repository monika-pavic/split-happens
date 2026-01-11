class APIServiceException(Exception):
    """Base exception for API service errors."""
    pass

class UserNotFoundException(APIServiceException):
    """Raised when user with given data isn't found"""
    pass

class UserAlreadyExistsException(APIServiceException):
    """Raised when user with given data already exists."""
    pass

class FailedToConvertUsersException(APIServiceException):
    """Raisen when a user cannot be converted from db schema to paydantic model."""
    pass