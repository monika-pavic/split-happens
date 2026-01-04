class DatabaseOperationException(Exception):
    """Raised when a database operation fails."""
    pass

class FailedToGetDebitsException(DatabaseOperationException):
     """Raised when fetching debits from the database fails."""
     pass
class FailedToConvertDebitsException(DatabaseOperationException):
    """Raised when fetching debit from database fails"""
    pass

