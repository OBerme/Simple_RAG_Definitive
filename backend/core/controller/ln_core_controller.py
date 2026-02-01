
# Importamos los modelos de los servicios
from services.models.message import MessageData
from controller.persistencia.ln_persistencia import LNPersistencia

class LNCoreController:
    
    def __init__(self):
        self.lnPersis = LNPersistencia()
    

    async def add_message(self, remote_user_id: str,  message_data: MessageData):
        return await self.lnPersis.add_message(remote_user_id, message_data)