from models.user import DoctorModel, UserModel
from schemas.user import DoctorSchema


async def promote_to_doctor(user: UserModel, data: DoctorSchema) -> UserModel:
    user.role = "doctor"
    # The rating always starts at zero and comes only from patient reviews.
    user.doctor_information = DoctorModel(**data.model_dump(), rating=0)
    await user.save()
    return user
