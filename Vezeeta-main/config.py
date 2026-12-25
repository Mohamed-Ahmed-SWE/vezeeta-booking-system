"""Settings read from environment variables or a local .env file."""
import os

from dotenv import load_dotenv

load_dotenv()


def required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"{name} is not set. Copy .env.example to .env first.")
    return value


MONGO_CONNECTION_STRING = required("MONGO_CONNECTION_STRING")
MONGO_DATABASE = os.getenv("MONGO_DATABASE", "vezeeta")

JWT_SECRET = required("JWT_SECRET")
JWT_ALGORITHM = "HS256"
JWT_TOKEN_EXPIRY = int(os.getenv("JWT_TOKEN_EXPIRY", "24"))  # hours

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]

# The first admin account is created only when both values are set.
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
