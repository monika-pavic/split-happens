class APIServiceException(Exception):
    """Base exception for API service errors."""
    pass

class FailedToConvertCategoriesException(APIServiceException):
    """Raised when fetching categories from the database fails."""
    pass

class FailedToConvertGroupsException(APIServiceException):
     """Raised when fetching groups from the database fails."""
     pass

class GroupNotFoundException(APIServiceException):
    """Raised when fetching groups from the database fails."""
    pass