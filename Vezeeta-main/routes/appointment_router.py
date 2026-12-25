from beanie import PydanticObjectId as ObjectId
from fastapi import APIRouter, Depends

from core.security import RoleChecker, get_current_user_instance
from models.appointment import AppointmentModel
from models.user import UserModel
from schemas.appointment import (
    AppointmentPatchSchema,
    AppointmentResponseSchema,
    AppointmentSchema,
    PatientAppointmentResponseSchema,
)
from services import appointments as service

router = APIRouter()


async def visible_appointment(
    appointment_id: ObjectId,
    user: UserModel = Depends(get_current_user_instance),
) -> AppointmentModel:
    return await service.get_visible_to(user, appointment_id)


@router.post("/", response_model=AppointmentModel)
async def create_appointment(
    data: AppointmentSchema,
    patient: UserModel = Depends(RoleChecker(["patient"])),
):
    return await service.book(data.doctor_id, patient, data.date)


@router.get("/by-patient", response_model=list[PatientAppointmentResponseSchema])
async def list_appointments_by_patient(
    patient: UserModel = Depends(RoleChecker(["patient"])),
):
    appointments = await AppointmentModel.find(
        AppointmentModel.patient_id == patient.id
    ).to_list()
    names = await service.names_by_id([item.doctor_id for item in appointments])
    return [
        PatientAppointmentResponseSchema(
            **item.model_dump(),
            patient_name=f"{patient.first_name} {patient.last_name}",
            doctor_name=names[item.doctor_id],
        )
        for item in appointments
        if item.doctor_id in names
    ]


@router.get("/", response_model=list[AppointmentResponseSchema])
async def list_appointments(
    user: UserModel = Depends(RoleChecker(["doctor", "admin"])),
):
    appointments = await AppointmentModel.find(
        AppointmentModel.doctor_id == user.id
    ).to_list()
    names = await service.names_by_id([item.patient_id for item in appointments])
    return [
        AppointmentResponseSchema(
            **item.model_dump(), patient_name=names[item.patient_id]
        )
        for item in appointments
        if item.patient_id in names
    ]


@router.get("/{appointment_id}", response_model=AppointmentModel)
async def get_appointment(
    appointment: AppointmentModel = Depends(visible_appointment),
):
    return appointment


@router.put(
    "/{appointment_id}",
    response_model=AppointmentModel,
    dependencies=[Depends(RoleChecker(["doctor", "admin"]))],
)
async def update_appointment(
    data: AppointmentPatchSchema,
    appointment: AppointmentModel = Depends(visible_appointment),
):
    appointment.status = data.status
    await appointment.save()
    return appointment


@router.delete("/{appointment_id}", response_model=dict)
async def delete_appointment(
    appointment: AppointmentModel = Depends(visible_appointment),
):
    await appointment.delete()
    return {"message": "Appointment deleted successfully"}
