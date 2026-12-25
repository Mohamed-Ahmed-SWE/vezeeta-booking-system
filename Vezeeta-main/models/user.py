from typing import Annotated, Optional

import phonenumbers
from beanie import Document, Indexed
from pydantic import BaseModel, Field, field_validator


def normalize_phone_number(value: str) -> str:
    try:
        number = phonenumbers.parse(value, "EG")
    except phonenumbers.NumberParseException:
        raise ValueError("Invalid phone number")
    if not phonenumbers.is_valid_number_for_region(number, "EG"):
        raise ValueError("Invalid phone number")
    return phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.E164)


class DoctorModel(BaseModel):
    specialty: str
    experience: int
    price: float
    rating: float
    location: str
    waiting_time: int


class UserModel(Document):
    first_name: str
    last_name: str
    gender: str
    email: Annotated[str, Indexed(unique=True)]
    image_url: Optional[str] = None
    phone_number: Annotated[str, Indexed(unique=True)]
    medical_history: Optional[str] = None
    hashed_password: str
    role: Annotated[str, Indexed()] = Field(default="patient")
    doctor_information: Optional[DoctorModel] = None

    @field_validator("phone_number")
    @classmethod
    def validate_phone_number(cls, value: str) -> str:
        return normalize_phone_number(value)
