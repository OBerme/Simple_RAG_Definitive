from pydantic import BaseModel
class MessageCreate(BaseModel):
    remote_user_id: str
    remote_conver_id: str
    # title: str
    content: str
    user_question: str
    msg_type: str
    

class MessageData(BaseModel):
    content: str
    msg_type: str
    user_question: str
    conver_title: str
