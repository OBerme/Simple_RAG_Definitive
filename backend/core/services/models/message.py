from pydantic import BaseModel

class MessageData(BaseModel):
    content: str
    msg_type: str
    user_question: str
    conver_title: str
