from typing import Dict

from beanie import PydanticObjectId as ObjectId
from fastapi import APIRouter, Depends, Request
from pymongo.errors import DuplicateKeyError

from core.exceptions import (
    ConflictException,
    InvalidCredentialsException,
    NotFoundException,
)
from core.security import (
    OAUTH2_SCHEME,
    RoleChecker,
    add_token_to_blacklist,
    authenticate_user,
    create_access_token,
    get_current_user_instance,
    get_password_hash,
)
from models.user import UserModel
from schemas.user import (
    DoctorSchema,
    DoctorUserResponse,
    LoginUserSchema,
    UserResponse,
    UserSchema,
)
from services import login_guard
from services.doctors import promote_to_doctor

router = APIRouter()


@router.post("/register", response_model=UserResponse)
async def register_user(data: UserSchema):
    # Every new account is a patient. Only an admin can change the role.
    user = UserModel(
        **data.model_dump(exclude={"password"}),
        hashed_password=get_password_hash(data.password.get_secret_value()),
    )
    try:
        await user.insert()
    except DuplicateKeyError:
        raise ConflictException("This email or phone number is already registered")
    return UserResponse(token=create_access_token(user), **user.model_dump())


@router.post("/login", response_model=UserResponse)
async def login_user(data: LoginUserSchema, request: Request):
    address = request.client.host if request.client else "unknown"
    key = f"{address}|{data.email.lower()}"
    login_guard.check(key)

    user = await authenticate_user(data.email, data.password.get_secret_value())
    if user is None:
        login_guard.record_failure(key)
        raise InvalidCredentialsException()

    login_guard.reset(key)
    return UserResponse(token=create_access_token(user), **user.model_dump())


@router.post(
    "/logout",
    response_model=Dict[str, str],
    dependencies=[Depends(get_current_user_instance)],
)
async def logout_user(token: str = Depends(OAUTH2_SCHEME)):
    await add_token_to_blacklist(token)
    return {"message": "Successfully logged out"}


@router.get("/", response_model=UserResponse)
async def current_user(
    user: UserModel = Depends(get_current_user_instance),
    token: str = Depends(OAUTH2_SCHEME),
):
    return UserResponse(token=token, **user.model_dump())


@router.put(
    "/{user_id}/make-doctor",
    response_model=DoctorUserResponse,
    dependencies=[Depends(RoleChecker(["admin"]))],
)
async def make_user_doctor(user_id: ObjectId, data: DoctorSchema):
    user = await UserModel.get(user_id)
    if not user:
        raise NotFoundException("User")
    user = await promote_to_doctor(user, data)
    return DoctorUserResponse(**user.model_dump())
