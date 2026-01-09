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
    
    
    #Pre: db_name tiene que ser el nombre de la base de datos para las conversaciones
    #Post: devuelve la nueva conversacion creada, con el id nuevo creado
    def create_conversation(self, db_name, remote_conver_id, numConver):
        """
        Crea una nueva conversación vinculada al ID de MongoDB del usuario.
        """
        
        
        conversation_doc = {        
            CONVER_ID_PROPERTY: remote_conver_id, # ID que viene de fuera (ej. de WhatsApp/Telegram)
            
            "createdAt": datetime.utcnow(),
            "status": "active",
            "numConver": numConver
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
            {"$setOnInsert": {"remoteId": clean_remote_id, "numConver": 0}},
            upsert=True,
            return_document=True
        )
        return user
    
    def create_message(self, conver_id, content, msg_type='text'):
        
        message_doc = {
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
    
    def public_create_message(self, remote_user_id, remote_conver_id, content, msg_type='text'):
        conver = None
        conver_id = None
        
        user = self.get_or_create_user(remote_user_id)
        user_id = user["_id"]
        numConver = user["numConver"]+1
        
        
        db_conver = self.get_conver_db_name(user_id)
        
        if self.exist_conversation(remote_conver_id, db_conver):
            conver = self.get_conversation(remote_conver_id, db_conver)
            conver_id = conver["_id"]
        else:
            self.update_num_conver_user(remote_user_id, numConver)
            conver = self.create_conversation( db_conver, remote_conver_id, numConver)
            conver_id = conver["_id"]
            
        self.create_message(conver_id, content, msg_type)
        return True
    
    
    def update_num_conver_user(self, remote_user_id, numConver):
        """
        Busca al usuario por su remoteId y devuelve el documento completo
        (incluyendo el _id generado por MongoDB).
        """
        
        # Filtro: ¿A quién queremos actualizar?
        filter_query = {"remoteId": remote_user_id}
        
        # Acción: ¿Qué queremos cambiar? Usa $set para no borrar el resto
        update_query = {"$set": {"numConver": numConver}}
        
        return self.db.users.update_one(filter_query, update_query)
        