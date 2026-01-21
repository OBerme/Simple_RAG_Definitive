from datetime import datetime
CONVER_ID_PROPERTY = "remote_id"

class DBConversationController:
    
    def __init__(self, db):
        self.db = db
        
    def get_conver_db_name_user_id(self, user_id):
        return f"{user_id}_conversation"
    
    def exist_conversation(self, remote_conver_id, db_name):
        conversation = self.db[db_name].find_one({CONVER_ID_PROPERTY: remote_conver_id})
        
        # Si 'conversation' no es None, es que existe
        return conversation is not None
    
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
    
    #Pre:
    #Post: it will return the conversation that has the remote_id as the variable "remote_conver_id"
    def get_conversation(self, remote_conver_id, db_name):
        """
        Busca una conversación por su ID remoto.
        Devuelve el documento si existe, o None si no.
        """
        return self.db[db_name].find_one({CONVER_ID_PROPERTY: remote_conver_id})
    
    #Pre: db_name tiene que ser el nombre de la base de datos para las conversaciones
    #Post: devuelve la nueva conversacion creada, con el id nuevo creado
    def create_conversation(self, db_name, remote_conver_id):
        """
        Crea una nueva conversación vinculada al ID de MongoDB del usuario.
        """
        
        
        conversation_doc = {        
            CONVER_ID_PROPERTY: remote_conver_id, # ID que viene de fuera (ej. de WhatsApp/Telegram)
            "updatedAt": datetime.now(),
            "status": "active",
        }
        
        result = self.db[db_name].insert_one(conversation_doc)
        
        # Devolvemos el documento recién creado para tener el _id
        conversation_doc["_id"] = result.inserted_id
        return conversation_doc
    
    
    
    def update_conver_values(self, db_name_conver, remote_id):
        # Filtro: ¿A quién queremos actualizar?
        filter_query = {CONVER_ID_PROPERTY: remote_id}
        update_query = {"$set": {"updatedAt": datetime.utcnow()}}
        
        result = self.db[db_name_conver].update_one(filter_query, update_query)
        
        # Útil para debuguear: saber si el remote_id existía
        if result.matched_count == 0:
            print(f"⚠️ No se encontró conversación con remoteId: {remote_id}")
        return result
