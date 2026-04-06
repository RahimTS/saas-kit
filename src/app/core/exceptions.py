from __future__ import annotations


class AppException(Exception):
    """Base application exception with HTTP status code and detail message."""

    status_code: int = 500

    def __init__(self, detail: str) -> None:
        self.detail = detail
        super().__init__(detail)


class NotFoundException(AppException):
    """Raised when a requested resource does not exist."""

    status_code = 404


class BadRequestException(AppException):
    """Raised when the request is malformed or contains invalid data."""

    status_code = 400


class UnauthorizedException(AppException):
    """Raised when authentication is required but not provided."""

    status_code = 401


class ForbiddenException(AppException):
    """Raised when the authenticated user lacks permission for the action."""

    status_code = 403


class ConflictException(AppException):
    """Raised when the request conflicts with existing resource state."""

    status_code = 409
