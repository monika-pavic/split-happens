class DatabaseOperationException(Exception):
    """Raised when a database operation fails."""
    pass

class FailedToGetCategoriesException(DatabaseOperationException):
    """Raised when fetching categories from the database fails."""
    pass
class FailedToConvertTransactionsException(DatabaseOperationException):
    """Raised when fetching transactions from the database fails."""
    pass

class FailedToConvertGroupsException(DatabaseOperationException):
    """Raised when fetching groups from the database fails."""
    pass