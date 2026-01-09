from pymongo import MongoClient,ASCENDING
from bson import ObjectId
from datetime import datetime

CONVER_ID_PROPERTY = "remote_id"
class MessageManager:
    def __init__(self, connection_string, db_name):
        # Conectamos a la base de datos
        self.client = MongoClient(connection_string)
        self.db = self.client[db_name]
        
        self.db.users.create_index([("remoteId", ASCENDING)], unique=True)
    
    
    def exist_conversation(self, remote_conver_id, db_name):
        conversation = self.db[db_name].find_one({CONVER_ID_PROPERTY: remote_conver_id})
        
        # Si 'conversation' no es None, es que existe
        return conversation is not None
    
    def get_conversation(self, remote_conver_id, db_name):
        """
        Busca una conversación por su ID remoto.
        Devuelve el documento si existe, o None si no.
        """
            
        
        return self.db[db_name].find_one({CONVER_ID_PROPERTY: remote_conver_id})
    
    # def get_or_create_conversation(self, remote_user_id, remote_conver_id, title, numConver):
    #     """
    #     Busca al usuario por su remoteId y devuelve el documento completo
    #     (incluyendo el _id generado por MongoDB).
    #     """
    #     db_id = f"{remote_user_id}_conversation"
        
    #     # Upsert: Si no existe, lo crea. Si existe, lo devuelve.
    #     conver = self.db[db_id].find_one_and_update(
    #         {"remoteId": remote_conver_id},
    #         {"$setOnInsert": {"remoteId": remote_conver_id, "title": title, "order": numConver}},
    #         upsert=True,
    #         return_document=True
    #     )
    #     return conver
    
    def get_conver_db_name(self, user_id):
        return f"{user_id}_conversation"
    
    def get_message_db_name(self, conver_id):
        return f"{conver_id}_message"
    
    
    #Pre: db_name tiene que ser el nombre de la base de datos para las conversaciones
    #Post: devuelve la nueva conversacion creada, con el id nuevo creado
    def create_conversation(self, db_name, remote_conver_id):
        """
        Crea una nueva conversación vinculada al ID de MongoDB del usuario.
        """
        
        
        conversation_doc = {        
            CONVER_ID_PROPERTY: remote_conver_id, # ID que viene de fuera (ej. de WhatsApp/Telegram)
            "updatedAt": datetime.utcnow(),
            "status": "active",
        }
        
        result = self.db[db_name].insert_one(conversation_doc)
        
        # Devolvemos el documento recién creado para tener el _id
        conversation_doc["_id"] = result.inserted_id
        return conversation_doc
    
    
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
    
    
    
    def create_message(self,db_name, content, msg_type, question):
        
        message_doc = {
            "question":question,
            "response": content.strip(),
            "createdAt": datetime.utcnow(),
            "type": msg_type,
        }
        
        result = self.db[db_name].insert_one(message_doc)
        
        return result
    
    
    def update_conver_values(self, db_name_conver, remote_id):
        # Filtro: ¿A quién queremos actualizar?
        filter_query = {"remote_id": remote_id}
        update_query = {"$set": {"updatedAt": datetime.utcnow()}}
        
        result = self.db[db_name_conver].update_one(filter_query, update_query)
        
        # Útil para debuguear: saber si el remote_id existía
        if result.matched_count == 0:
            print(f"⚠️ No se encontró conversación con remoteId: {remote_id}")
        return result
    
    def on_message_append_2_conver(self, db_name_conver, remote_conver_id, exists_conver):
        if exists_conver:
            self.update_conver_values( db_name_conver, remote_conver_id)
        