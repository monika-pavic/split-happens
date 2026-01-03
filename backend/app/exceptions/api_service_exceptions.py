class APIServiceException(Exception):
    """Base exception for API service errors."""
    pass

class FailedToConvertCategoriesException(APIServiceException):
    """Raised when fetching categories from the database fails."""
    pass

class FailedToConvertUsersException(APIServiceException):
    """Raised when fetching user from database fails"""
    pass

class UserNotFoundException(APIServiceException):
    """Raised when user with given data isn't found"""
    pass

class UserAlreadyExistsException(APIServiceException):
    """Raised when user with given data already exists."""
    pass

class DebitNotFoundException(APIServiceException):
    """Raised when debit with given data isn't found"""
    pass

class FailedToConvertDebitsException(APIServiceException):
    """Raised when fetching debit from database fails"""
    pass
