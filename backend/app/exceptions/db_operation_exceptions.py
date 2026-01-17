class DatabaseOperationException(Exception):
    """Raised when a database operation fails."""
    pass

<<<<<<< HEAD
class FailedToGetDebitsException(DatabaseOperationException):
     """Raised when fetching debits from the database fails."""
     pass
class FailedToConvertDebitsException(DatabaseOperationException):
    """Raised when fetching debit from database fails"""
    pass

=======
class FailedToGetUsersException(DatabaseOperationException):
    """Raised when fetching users from the database fails."""
    pass

class FailedToGetCategoriesException(DatabaseOperationException):
    """Raised when fetching catgegories from the database fails."""
    pass

class FailedToConvertTransactionsException(DatabaseOperationException):
    """Raised when fetching categories from the database fails."""
    pass

class CategoryNotFoundException(Exception):
    """Raised when a category is not found in the database"""
    pass

class TransactionNotFoundException(Exception):
    """Raised when a transaction is not found in the database"""
    pass


>>>>>>> feat/transactions
