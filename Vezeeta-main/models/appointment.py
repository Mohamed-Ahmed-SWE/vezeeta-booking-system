from typing import Optional

import pymongo
from beanie import Document, PydanticObjectId as ObjectId
from pydantic import Field


class AppointmentModel(Document):
    patient_id: ObjectId
    doctor_id: ObjectId
    date: str
    status: str = Field(default="pending")
    # One value per doctor and time. The unique index stops double booking.
    slot_key: Optional[str] = None

    class Settings:
        indexes = [
            pymongo.IndexModel(
                [("slot_key", pymongo.ASCENDING)],
                unique=True,
                # Appointments saved before this field existed are skipped.
                partialFilterExpression={"slot_key": {"$type": "string"}},
            ),
        ]
