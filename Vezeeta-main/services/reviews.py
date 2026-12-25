from pymongo.errors import DuplicateKeyError

from core.exceptions import ConflictException, NotFoundException
from models.review import Review
from models.user import UserModel
from schemas.review import ReviewSchema


async def add_review(data: ReviewSchema, patient: UserModel) -> Review:
    doctor = await UserModel.get(data.doctor_id)
    if not doctor or doctor.role != "doctor":
        raise NotFoundException("Doctor")

    already_reviewed = ConflictException("You have already reviewed this doctor")
    if await Review.find_one(
        Review.patient_id == patient.id, Review.doctor_id == doctor.id
    ):
        raise already_reviewed

    review = Review(
        **data.model_dump(),
        patient_id=patient.id,
        review_key=f"{patient.id}|{doctor.id}",
    )
    try:
        await review.insert()
    except DuplicateKeyError:
        raise already_reviewed

    rating = await Review.find(Review.doctor_id == doctor.id).avg(Review.rating)
    await doctor.set({"doctor_information.rating": round(rating, 1)})
    return review
