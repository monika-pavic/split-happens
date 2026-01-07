class DatabaseOperationException(Exception):
    """Raised when a database operation fails."""
    pass

class FailedToGetUsersException(DatabaseOperationException):
    """Raised when fetching users from the database fails."""
    pass
<<<<<<< HEAD
=======
class FailedToConvertTransactionsException(DatabaseOperationException):
    """Raised when fetching categories from the database fails."""
    pass
class CategoryNotFoundException(Exception):
    """Raised when a category is not found in the database"""
    pass
>>>>>>> origin/feat/categories
