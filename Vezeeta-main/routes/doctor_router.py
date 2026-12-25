from beanie import PydanticObjectId as ObjectId
from fastapi import APIRouter, Response

from core.exceptions import NotFoundException
from models.user import UserModel
from schemas.user import DoctorUserResponse

router = APIRouter()


@router.get("/", response_model=list[DoctorUserResponse])
async def get_all_doctors(response: Response):
    # The list is public and changes rarely, so browsers may reuse it briefly.
    response.headers["Cache-Control"] = "public, max-age=30"
    doctors = await UserModel.find(UserModel.role == "doctor").to_list()
    return [DoctorUserResponse(**doctor.model_dump()) for doctor in doctors]


@router.get("/{doctor_id}", response_model=DoctorUserResponse)
async def get_doctor_by_id(doctor_id: ObjectId):
    doctor = await UserModel.get(doctor_id)
    if not doctor or doctor.role != "doctor":
        raise NotFoundException("Doctor")
    return DoctorUserResponse(**doctor.model_dump())
