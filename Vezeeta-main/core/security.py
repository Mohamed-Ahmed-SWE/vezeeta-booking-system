from datetime import datetime, timedelta, timezone
from typing import List, Optional

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, ValidationError

from config import JWT_ALGORITHM, JWT_SECRET, JWT_TOKEN_EXPIRY
from core.exceptions import (
    CredentialsException,
    NotAuthenticatedException,
    NotEnoughPermissionsException,
    TokenBlackListedException,
)
from models.blacklist_token import BlacklistToken
from models.user import UserModel


class TokenContent(BaseModel):
    email: str
    role: str


PWD_CONTEXT = CryptContext(schemes=["bcrypt"], deprecated="auto")
OAUTH2_SCHEME = OAuth2PasswordBearer(tokenUrl="/user/login", auto_error=False)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return PWD_CONTEXT.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return PWD_CONTEXT.hash(password)


async def authenticate_user(email: str, password: str) -> Optional[UserModel]:
    """Return the user when the email and password match."""
    user = await UserModel.find_one(UserModel.email == email)
    if user is None or not verify_password(password, user.hashed_password):
        return None
    return user


def create_access_token(user: UserModel) -> str:
    content = TokenContent(email=user.email, role=user.role)
    expire = datetime.now(timezone.utc) + timedelta(hours=JWT_TOKEN_EXPIRY)
    return jwt.encode(
        {"exp": expire, "sub": content.model_dump_json()},
        JWT_SECRET,
        algorithm=JWT_ALGORITHM,
    )


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except JWTError:
        raise CredentialsException()


async def add_token_to_blacklist(token: str) -> None:
    expiry = datetime.fromtimestamp(decode_token(token)["exp"], timezone.utc)
    await BlacklistToken(token=token, expiry=expiry).insert()


async def is_token_blacklisted(token: str) -> bool:
    return await BlacklistToken.find_one(BlacklistToken.token == token) is not None


async def get_current_user_instance(
    token: Optional[str] = Depends(OAUTH2_SCHEME),
) -> UserModel:
    """Decode the JWT and return its user."""
    if token is None:
        raise NotAuthenticatedException()

    payload = decode_token(token)
    if await is_token_blacklisted(token):
        raise TokenBlackListedException()

    try:
        content = TokenContent.model_validate_json(payload.get("sub") or "")
    except ValidationError:
        raise CredentialsException()

    user = await UserModel.find_one(UserModel.email == content.email)
    if user is None:
        raise CredentialsException()
    return user


class RoleChecker:
    """Dependency that returns the current user when the role is allowed."""

    def __init__(self, allowed_roles: List[str]):
        self.allowed_roles = allowed_roles

    async def __call__(
        self, user: UserModel = Depends(get_current_user_instance)
    ) -> UserModel:
        if user.role not in self.allowed_roles:
            raise NotEnoughPermissionsException()
        return user
