from beanie import PydanticObjectId as ObjectId
from fastapi import APIRouter, Depends

from core.security import RoleChecker
from models.review import Review
from models.user import UserModel
from schemas.review import ReviewSchema
from services import reviews as service

router = APIRouter()


@router.get("/{doctor_id}/allReviews", response_model=list[Review])
async def get_all_reviews(doctor_id: ObjectId):
    return await Review.find(Review.doctor_id == doctor_id).to_list()


@router.post("/setReview", response_model=Review)
async def post_review(
    review: ReviewSchema,
    patient: UserModel = Depends(RoleChecker(["patient"])),
):
    return await service.add_review(review, patient)
