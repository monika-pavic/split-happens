class APIServiceException(Exception):
    """Base exception for API service errors."""
    pass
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

class InvalidPasswordException(APIServiceException):
    """Raised when a user tries to set an invalid password"""
    pass


