
# Importamos los modelos de los servicios
from services.models.message import MessageData
from controller.persistencia.ln_persistencia import LNPersistencia

class LNCoreController:
    
    def __init__(self):
        self.lnPersis = LNPersistencia()

    async def add_message(self, remote_user_id: str,  message_data: MessageData):
        return await self.lnPersis.add_message(remote_user_id, message_data)
    
    async def list_messages(self, remote_user_id, remote_conver_id):
        return await self.lnPersis.list_messages( remote_user_id, remote_conver_id)

    async def list_conversations(self, remote_user_id: str):
        return await self.lnPersis.list_conversations(remote_user_id)

    async def add_message(self, remote_user_id: str,  message_data: MessageData):
        return await self.lnPersis.add_message(remote_user_id, message_data)