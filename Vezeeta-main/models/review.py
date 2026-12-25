from typing import Optional

import pymongo
from beanie import Document, PydanticObjectId as ObjectId
from pydantic import Field


class Review(Document):
    patient_id: ObjectId
    doctor_id: ObjectId
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str]
    angry: Optional[bool]
    # One value per patient and doctor. The unique index stops repeated reviews.
    review_key: Optional[str] = None

    class Settings:
        indexes = [
            pymongo.IndexModel(
                [("review_key", pymongo.ASCENDING)],
                unique=True,
                # Reviews saved before this field existed are skipped.
                partialFilterExpression={"review_key": {"$type": "string"}},
            ),
        ]
