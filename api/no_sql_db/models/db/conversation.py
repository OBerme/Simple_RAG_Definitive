from pydantic import BaseModel

class Conversation(BaseModel):
    remoteId: str
    updatedAt: datetime
    status: str