from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .api_service_exceptions import (
    APIServiceException,
    DebitNotFoundException,
    ForbiddenOperationException,
    GroupNotFoundException,
    InvalidGroupOperationException,
    UserAlreadyExistsException,
    UserNotFoundException,
)
from .authentication_exceptions import InvalidCredentials
from .db_operation_exceptions import (
    CategoryNotFoundException,
    DatabaseOperationException,
    TransactionNotFoundException,
)


def register_exception_handlers(app: FastAPI) -> None:
    def unhandled_exception_handler(request: Request, exc: Exception):
        return JSONResponse(status_code=500, content={"detail": "Internal server error"})

    def database_operation_exception_handler(
        request: Request, exc: Exception
    ):
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    def api_service_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    def not_found_exception_handler(request: Request, exc: Exception):
        # Safe to expose at most a generic message
        return JSONResponse(status_code=404, content={"detail": "Not found"})

    def conflict_exception_handler(request: Request, exc: Exception):
        return JSONResponse(status_code=409, content={"detail": "Conflict"})

    def forbidden_exception_handler(request: Request, exc: Exception):
        return JSONResponse(status_code=403, content={"detail": "Forbidden"})

    def bad_request_exception_handler(
        request: Request, exc: Exception
    ):
        return JSONResponse(status_code=400, content={"detail": "Bad request"})

    def invalid_credentials_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=401,
            content={"detail": "Incorrect email or password"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    app.add_exception_handler(Exception, unhandled_exception_handler)
    app.add_exception_handler(DatabaseOperationException, database_operation_exception_handler)
    app.add_exception_handler(APIServiceException, api_service_exception_handler)

    app.add_exception_handler(DebitNotFoundException, not_found_exception_handler)
    app.add_exception_handler(UserNotFoundException, not_found_exception_handler)
    app.add_exception_handler(GroupNotFoundException, not_found_exception_handler)
    app.add_exception_handler(CategoryNotFoundException, not_found_exception_handler)
    app.add_exception_handler(TransactionNotFoundException, not_found_exception_handler)

    app.add_exception_handler(UserAlreadyExistsException, conflict_exception_handler)
    app.add_exception_handler(ForbiddenOperationException, forbidden_exception_handler)
    app.add_exception_handler(InvalidGroupOperationException, bad_request_exception_handler)
    app.add_exception_handler(InvalidCredentials, invalid_credentials_exception_handler)
