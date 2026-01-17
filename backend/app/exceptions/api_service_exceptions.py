class APIServiceException(Exception):
    """Base exception for API service errors."""
    pass

<<<<<<< HEAD

class DebitNotFoundException(APIServiceException):
    """Raised when debit with given data isn't found"""
    pass


=======
class UserNotFoundException(APIServiceException):
    """Raised when user with given data isn't found"""
    pass

class FailedToConvertGroupsException(APIServiceException):
     """Raised when fetching groups from the database fails."""
     pass

class GroupNotFoundException(APIServiceException):
    """Raised when fetching groups from the database fails."""
    pass
class UserAlreadyExistsException(APIServiceException):
    """Raised when user with given data already exists."""
    pass
>>>>>>> feat/transactions
