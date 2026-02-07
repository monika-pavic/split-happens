class AuthenticationException(Exception):
    pass

class InvalidCredentials(AuthenticationException):
    pass

class InvalidTokenException(Exception):
    pass
