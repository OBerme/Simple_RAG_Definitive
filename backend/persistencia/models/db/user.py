from pydantic import BaseModel

class User(BaseModel):
    remoteId: str 