from pymongo import MongoClient,ASCENDING
from bson import ObjectId
from datetime import datetime

CONVER_ID_PROPERTY = "remote_id"
REMOTE_USER_ID = "remoteId"

USERS_DB = "users"
USER_DB_USER_ID = "_id"

class MessageManager:
    def __init__(self, connection_string, db_name):
        # Conectamos a la base de datos
        self.client = MongoClient(connection_string)
        self.db = self.client[db_name]
        
        self.db.users.create_index([("remoteId", ASCENDING)], unique=True)
        
    def get_user_by_remote_id(self, remote_id: str):
        """
        Busca un usuario en la base de datos usando su identificador remoto.
        """
        # Buscamos en la colección 'users' el campo 'remote_id' o 'remoteId'
        # Asegúrate de que el nombre del campo coincida con el de tu base de datos
        user = self.db[USERS_DB].find_one({REMOTE_USER_ID: remote_id})
        
        # if user:
        # #     # Convertimos el _id de Mongo a string para evitar líos en el JSON
        #     # user["_id"] = str(user["_id"])
        #     return user
        
        return user
    
    def exists_user(self, remote_id) :
        
        user = self.db.users.find_one({REMOTE_USER_ID: remote_id})
        
        # Si 'user' no es None, es que existe
        return user is not None
        
    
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
    
    #Pre: the user should exists in the database
    #Post: it will return the db_name of the conversations of the user
    def get_conver_db_name(self, remote_user_id):
        user = self.get_user_by_remote_id(remote_user_id)
        return self.get_conver_db_name_user_id(user[USER_DB_USER_ID])
    
    def get_conver_db_name_user_id(self, user_id):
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
    
    
    def get_conversations(self, db_name, page_limit=20):
        collection = self.db[db_name]
    
        # 2. Buscamos todas, ordenamos por la más reciente y limitamos el resultado
        # Usamos "updatedAt" para que las que tienen mensajes nuevos salgan arriba
        cursor = collection.find().sort("updatedAt", -1).limit(page_limit)
        
        # 3. Convertimos el cursor a una lista (puedes usar el helper para los IDs)
        conversations = []
        for conv in cursor:
            conv["_id"] = str(conv["_id"]) # Convertimos ObjectId a string para el frontend
            conversations.append(conv)
            
        return conversations
        
    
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
        