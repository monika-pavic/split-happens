class DatabaseOperationException(Exception):
    """Raised when a database operation fails."""
    pass

class FailedToGetCategoriesException(DatabaseOperationException):
    """Raised when fetching categories from the database fails."""
    pass
class FailedToConvertTransactionsException(DatabaseOperationException):
    """Raised when fetching categories from the database fails."""
    pass

class FailedToGetDebitsException(DatabaseOperationException):
     """Raised when fetching debits from the database fails."""
     pass

