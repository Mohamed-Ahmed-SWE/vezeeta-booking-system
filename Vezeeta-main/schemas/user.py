from typing import Annotated, Literal, Optional

from beanie import PydanticObjectId as ObjectId
from pydantic import AfterValidator, BaseModel, EmailStr, Field, SecretStr

from models.user import DoctorModel, normalize_phone_number

Name = Annotated[str, Field(min_length=1, max_length=50)]


class UserSchema(BaseModel):
    first_name: Name
    last_name: Name
    gender: Literal["male", "female"]
    email: EmailStr
    image_url: Optional[str] = None
    # bcrypt reads only the first 72 bytes.
    password: SecretStr = Field(min_length=8, max_length=72)
    phone_number: Annotated[str, AfterValidator(normalize_phone_number)]
    medical_history: Optional[str] = None


class LoginUserSchema(BaseModel):
    email: str
    password: SecretStr


class UserResponse(BaseModel):
    id: ObjectId
    token: str
    email: str
    role: str
    first_name: str
    last_name: str
    phone_number: str
    image_url: Optional[str] = None


class DoctorSchema(BaseModel):
    specialty: str = Field(min_length=1, max_length=100)
    price: float = Field(ge=0)
    experience: int = Field(ge=0, le=80)
    location: str = Field(min_length=1, max_length=100)
    waiting_time: int = Field(ge=0)


class DoctorUserResponse(BaseModel):
    """What everyone can see. No contact details or medical history."""

    id: ObjectId
    first_name: str
    last_name: str
    gender: str
    image_url: Optional[str] = None
    role: str
    doctor_information: DoctorModel
