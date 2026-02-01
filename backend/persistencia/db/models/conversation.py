from datetime import datetime
from pydantic import BaseModel
class UserBD(BaseModel):
    id: str
    remoteId: str
    updatedAt: datetime