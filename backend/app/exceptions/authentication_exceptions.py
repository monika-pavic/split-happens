from __future__ import annotations

from .base_exceptions import AuthenticationError


class AuthenticationException(AuthenticationError):
    """Base exception for authentication/authorization errors."""

class InvalidCredentials(AuthenticationException):
    pass

class InvalidTokenException(AuthenticationException):
    pass
