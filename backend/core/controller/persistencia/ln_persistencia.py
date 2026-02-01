from .persistencia import Persistencia
from services.models.message import MessageData

class LNPersistencia:
    def __init__(self):
        self.persis = Persistencia()

    async def list_messages(self, remote_user_id, remote_conver_id):
        return await self.persis.list_messages( remote_user_id, remote_conver_id)


    async def list_conversations(self, remote_user_id: str):
        return await self.persis.list_conversations( remote_user_id)

    async def add_message(self, remote_user_id: str,  message_data: MessageData):
        # return self.persis.add_message(self, remote_user_id  message_data)
        return await self.persis.add_message(remote_user_id, message_data)
    
    async def add_first_message(self, remote_user_id: str,  message_data: MessageData):
                # return self.persis.add_message(self, remote_user_id  message_data)
        return await self.persis.add_first_message(remote_user_id, message_data)