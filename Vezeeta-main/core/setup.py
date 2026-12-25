from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient

from config import (
    ADMIN_EMAIL,
    ADMIN_PASSWORD,
    MONGO_CONNECTION_STRING,
    MONGO_DATABASE,
)
from core.security import get_password_hash
from models.appointment import AppointmentModel
from models.blacklist_token import BlacklistToken
from models.review import Review
from models.role_request import RoleRequest
from models.user import UserModel


async def create_admin_user() -> None:
    """Create the first admin when ADMIN_EMAIL and ADMIN_PASSWORD are set."""
    if not (ADMIN_EMAIL and ADMIN_PASSWORD):
        return
    if await UserModel.find_one(UserModel.email == ADMIN_EMAIL):
        return
    await UserModel(
        first_name="Admin",
        last_name="User",
        email=ADMIN_EMAIL,
        role="admin",
        gender="male",
        hashed_password=get_password_hash(ADMIN_PASSWORD),
        phone_number="01000000000",
    ).insert()


async def start_beanie() -> AsyncIOMotorClient:
    client = AsyncIOMotorClient(MONGO_CONNECTION_STRING)
    await init_beanie(
        database=client[MONGO_DATABASE],
        document_models=[
            UserModel,
            BlacklistToken,
            AppointmentModel,
            Review,
            RoleRequest,
        ],
    )
    return client
