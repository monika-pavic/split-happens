class APIServiceException(Exception):
    """Base exception for API service errors."""
    pass

class FailedToConvertCategoriesException(APIServiceException):
    """Raised when fetching categories from the database fails."""
    pass
class TransactionNotFoundException(Exception):
    """Transaction with id {transaction_id} not found"""
    pass
