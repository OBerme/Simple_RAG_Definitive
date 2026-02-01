from pydantic import BaseModel

class UserBD(BaseModel):
    id: str
    remoteId: str