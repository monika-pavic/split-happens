class DatabaseOperationException(Exception):
    """Raised when a database operation fails."""
    pass

class FailedToGetUsersException(DatabaseOperationException):
    """Raised when fetching users from the database fails."""
    pass
