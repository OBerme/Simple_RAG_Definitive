from pydantic import BaseModel

class Message(BaseModel):
    question: str
    response: str
    createdAt: datetime
    type: str