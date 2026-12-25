from fastapi import HTTPException, status


class NotFoundException(HTTPException):
    def __init__(self, name: str) -> None:
        super().__init__(status.HTTP_404_NOT_FOUND, f"{name} not found")


class ConflictException(HTTPException):
    def __init__(self, message: str) -> None:
        super().__init__(status.HTTP_409_CONFLICT, message)


class NotEnoughPermissionsException(HTTPException):
    def __init__(self) -> None:
        super().__init__(
            status.HTTP_403_FORBIDDEN, "You don't have enough permissions"
        )


class TooManyAttemptsException(HTTPException):
    def __init__(self) -> None:
        super().__init__(
            status.HTTP_429_TOO_MANY_REQUESTS,
            "Too many failed logins. Try again in a few minutes.",
        )


class UnauthorizedException(HTTPException):
    """Base class for every 401 answer."""

    message = "Not authenticated"

    def __init__(self) -> None:
        super().__init__(
            status.HTTP_401_UNAUTHORIZED,
            self.message,
            headers={"WWW-Authenticate": "Bearer"},
        )


class NotAuthenticatedException(UnauthorizedException):
    pass


class CredentialsException(UnauthorizedException):
    message = "Could not validate credentials"


class TokenBlackListedException(UnauthorizedException):
    message = "Token has been blacklisted"


class InvalidCredentialsException(UnauthorizedException):
    message = "Incorrect email or password"
