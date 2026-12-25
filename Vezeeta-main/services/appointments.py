from beanie import PydanticObjectId as ObjectId
from beanie.operators import In
from pymongo.errors import DuplicateKeyError

from core.exceptions import ConflictException, NotFoundException
from models.appointment import AppointmentModel
from models.user import UserModel


async def book(doctor_id: ObjectId, patient: UserModel, date: str) -> AppointmentModel:
    doctor = await UserModel.get(doctor_id)
    if not doctor or doctor.role != "doctor":
        raise NotFoundException("Doctor")

    date = " ".join(date.split())
    already_booked = ConflictException("This time is already booked")
    if await AppointmentModel.find_one(
        AppointmentModel.doctor_id == doctor.id, AppointmentModel.date == date
    ):
        raise already_booked

    appointment = AppointmentModel(
        doctor_id=doctor.id,
        patient_id=patient.id,
        date=date,
        slot_key=f"{doctor.id}|{date.lower()}",
    )
    try:
        # The unique index decides when two requests arrive together.
        await appointment.insert()
    except DuplicateKeyError:
        raise already_booked
    return appointment


async def get_visible_to(user: UserModel, appointment_id: ObjectId) -> AppointmentModel:
    """Return the appointment only to its patient, its doctor or an admin."""
    appointment = await AppointmentModel.get(appointment_id)
    if not appointment or (
        user.role != "admin"
        and user.id not in (appointment.patient_id, appointment.doctor_id)
    ):
        raise NotFoundException("Appointment")
    return appointment


async def names_by_id(user_ids: list[ObjectId]) -> dict[ObjectId, str]:
    """Load all names in one query instead of one query per appointment."""
    users = await UserModel.find(In(UserModel.id, user_ids)).to_list()
    return {user.id: f"{user.first_name} {user.last_name}" for user in users}
