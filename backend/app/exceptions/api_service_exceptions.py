class APIServiceException(Exception):
    """Base exception for API service errors."""
    pass


class DebitNotFoundException(APIServiceException):
    """Raised when debit with given data isn't found"""
    pass


