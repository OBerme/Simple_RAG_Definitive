from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime

class MessageManager:
    def __init__(self, connection_string, db_name):
        # Conectamos a la base de datos
        self.client = MongoClient(connection_string)
        self.db = self.client[db_name]

    def _get_collection_name(self, user_id):
        """
        Genera el nombre dinámico: user1_message
        """
        return f"user{user_id}_message"

    def create_message(self, user_id, conversation_id, content, msg_type='text'):
        """
        Inserta un mensaje validando los datos (como hacía tu Schema)
        """
        
        # 1. Validación (Simulando 'required: true' y 'trim: true')
        if not content or not isinstance(content, str):
            raise ValueError("El campo 'content' es obligatorio y debe ser texto.")
        
        clean_content = content.strip() # Esto es el trim: true
        
        if not conversation_id:
            raise ValueError("El 'conversationId' es obligatorio.")

        # 2. Preparar el documento (Simulando los tipos y defaults)
        message_doc = {
            "conversationId": ObjectId(conversation_id), # type: mongoose.ObjectId
            "createdAt": datetime.utcnow(),              # default: Date.now
            "type": msg_type,                            # default: 'text'
            "content": clean_content                     # type: String
        }

        # 3. Selección dinámica de la colección (tabla)
        collection_name = self._get_collection_name(user_id)
        collection = self.db[collection_name]

        # 4. Insertar
        result = collection.insert_one(message_doc)
        
        print(f"Mensaje guardado en la colección: {collection_name}")
        return result.inserted_id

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