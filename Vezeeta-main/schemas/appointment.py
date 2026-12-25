from typing import Literal, Optional
from pydantic import BaseModel, Field
from beanie import PydanticObjectId as ObjectId


class AppointmentSchema(BaseModel):
    doctor_id: ObjectId
    date: str = Field(..., min_length=1, max_length=100)


class AppointmentResponseSchema(BaseModel):
    id: ObjectId
    patient_id: ObjectId
    patient_name: str
    date: str
    status: Optional[str] = "pending"

class PatientAppointmentResponseSchema(BaseModel):
    id: ObjectId
    patient_id: ObjectId
    patient_name: str
    doctor_id: ObjectId
    doctor_name: str
    date: str
    status: Optional[str] = "pending"


class AppointmentPatchSchema(BaseModel):
    status: Literal["pending", "accepted"]
