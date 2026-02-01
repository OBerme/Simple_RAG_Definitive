from datetime import datetime
from pydantic import BaseModel
class MessageBD(BaseModel):
    question: str
    response: str
    remoteConverId: str
    createdAt: datetime
    type: str