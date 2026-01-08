from pymongo import MongoClient,ASCENDING
from bson import ObjectId
from datetime import datetime

class MessageManager:
    def __init__(self, connection_string, db_name):
        # Conectamos a la base de datos
        self.client = MongoClient(connection_string)
        self.db = self.client[db_name]
        
        self.db.users.create_index([("remoteId", ASCENDING)], unique=True)
    
    def get_or_create_conversation(self, remote_user_id, remote_conver_id, title):
        """
        Busca al usuario por su remoteId y devuelve el documento completo
        (incluyendo el _id generado por MongoDB).
        """
        db_id = f"{remote_user_id}_conversation"
        
        # Upsert: Si no existe, lo crea. Si existe, lo devuelve.
        conver = self.db[db_id].find_one_and_update(
            {"remoteId": remote_conver_id},
            {"$setOnInsert": {"remoteId": remote_conver_id, "title": title}},
            upsert=True,
            return_document=True
        )
        return conver
    
    def get_or_create_user(self, remote_id):
        """
        Busca al usuario por su remoteId y devuelve el documento completo
        (incluyendo el _id generado por MongoDB).
        """
        clean_remote_id = remote_id.strip()
        
        # Upsert: Si no existe, lo crea. Si existe, lo devuelve.
        user = self.db.users.find_one_and_update(
            {"remoteId": clean_remote_id},
            {"$setOnInsert": {"remoteId": clean_remote_id}},
            upsert=True,
            return_document=True
        )
        return user
    
    def create_message(self, conver_id, content, msg_type='text'):
        
        message_doc = {
            "order": 1,
            "conversationId": conver_id,
            "createdAt": datetime.utcnow(),
            "type": msg_type,
            "content": content.strip()
        }

        # 3. Guardamos en la tabla dinámica del usuario
        # Usamos el remoteId para el nombre de la tabla para que sea fácil de identificar
        db_id = f"{conver_id}_message"
        
        result = self.db[db_id].insert_one(message_doc)
        
        return result
    
    def public_create_message(self, remote_user_id, remote_conver_id, title, content, msg_type='text'):
        user = self.get_or_create_user(remote_user_id)
        user_id = user["_id"]
        
        conver = self.get_or_create_conversation( user_id, remote_conver_id, title)
        conver_id = conver["_id"]
        
        
        self.create_message(conver_id, content, msg_type)
        return True
    
# --- Ejemplo de uso ---

# Tu cadena de conexión (la típica de localhost o Atlas)

# manager = MessageManager(MONGO_URI, "mi_chat_app")

# # Simulamos que el usuario con ID 1 manda un mensaje
# nuevo_id = manager.create_message(
#     user_id=1, 
#     conversation_id="507f1f77bcf86cd799439011", # Un ID de ejemplo válido de Mongo
#     content="   Hola mundo desde Python   "       # Con espacios para probar el trim
# )

# print(f"ID del mensaje creado: {nuevo_id}")