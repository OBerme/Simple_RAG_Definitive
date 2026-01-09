from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import uuid

from database_interface import DBManagerInterface  # Del archivo 'database' importa la clase

import debugpy

# Permitir conexiones externas en el puerto 5678
debugpy.listen(("0.0.0.0", 5690))
print("Esperando a que el debugger se conecte...")


app = FastAPI()

# Configuración de MongoDB
# Nota: He puesto 'mongodb' como host porque suele ser el nombre del servicio en el docker-compose
MONGO_URL = "mongodb://admin:tu_password_seguro@mongodb:27017/"
client = AsyncIOMotorClient(MONGO_URL)
db = client["chatbot_db"]
conversations_col = db["conversations"]

# --- MODELOS DE DATOS (Basados en tu esquema) ---

class ConversationCreate(BaseModel):
    title: str
    user_id: str  # Relación obligatoria con User según tu diagrama

# --- HELPERS ---

def conversation_helper(conv) -> dict:
    return {
        "id": str(conv["_id"]),
        "title": conv["title"],
        "user_id": conv["user_id"],
        "created_at": conv["created_at"],
        "updated_at": conv["updated_at"],
        "messages": conv.get("messages", [])
    }

# --- ENDPOINTS ---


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
    

# @app.post("/conversations/create")
# async def create_conversation(conversation: ConversationCreate):
#     """Crea una Conversation vinculada a un User [1,N] -> [1,1]"""
#     new_conv = {
#         "title": conversation.title,
#         "user_id": conversation.user_id,
#         "created_at": datetime.utcnow(),
#         "updated_at": datetime.utcnow(),
#         "messages": []
#     }
    
#     result = await conversations_col.insert_one(new_conv)
#     return {"conversation_id": str(result.inserted_id), "message": "Conversación creada exitosamente"}

# @app.get("/conversations/list/{user_id}")
# async def list_conversations(user_id: str):
#     """Lista las conversaciones de un usuario específico"""
#     cursor = conversations_col.find({"user_id": user_id}).sort("updated_at", -1)
#     conversations = []
#     async for conv in cursor:
#         data = conversation_helper(conv)
#         data["message_count"] = len(data["messages"])
#         del data["messages"]
#         conversations.append(data)
#     return {"conversations": conversations}

@app.post("/{remote_user_id}/conversations/{remote_conver_id}/message")
async def add_message(remote_user_id: str, remote_conver_id: str, message_data: MessageData):
    manager = DBManagerInterface(MONGO_URL, "mi_chat_app")
    result = manager.public_create_message(remote_user_id, remote_conver_id, message_data.content, message_data.user_question)

    # if result.matched_count == 0:
    #     raise HTTPException(status_code=404, detail="Conversación no encontrada")
    
    return {"status": "Mensaje guardado"}

# @app.get("/conversations/{conversation_id}/messages")
# async def get_messages(conversation_id: str):
#     """Obtiene todos los mensajes de una conversación"""
#     try:
#         conv = await conversations_col.find_one({"_id": ObjectId(conversation_id)})
#     except:
#         raise HTTPException(status_code=400, detail="ID no válido")

#     if not conv:
#         raise HTTPException(status_code=404, detail="Conversación no encontrada")
    
#     return {"messages": conv.get("messages", [])}

if __name__ == "__main__":
    import uvicorn
    # uvicorn.run(app, host="0.0.0.0", port=8001)
    uvicorn.run("api_conversations:app", host="0.0.0.0", port=8001, reload=False)