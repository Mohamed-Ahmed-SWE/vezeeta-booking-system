from datetime import datetime
from typing import Annotated

import pymongo
from beanie import Document, Indexed


class BlacklistToken(Document):
    token: Annotated[str, Indexed(unique=True)]
    expiry: datetime

    class Settings:
        # MongoDB deletes each entry once the token itself has expired.
        indexes = [
            pymongo.IndexModel([("expiry", pymongo.ASCENDING)], expireAfterSeconds=0)
        ]
