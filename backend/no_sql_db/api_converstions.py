from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import uuid

# import sys
# import os

# # Esto detecta la carpeta donde está api_converstions.py y la marca como raíz
# root_path = os.path.dirname(os.path.abspath(__file__))
# if root_path not in sys.path:
#     sys.path.append(root_path)

from db.database_interface import DBManagerInterface  # Del archivo 'database' importa la clase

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
    conver_title: str



#Pre:
#Post: it will return a json message with this format:
# {
#     "messages" : [
#       {
#         "user_question": str,
#         "response": str
#       }
#    ]
# }
# The messages will be sorted by the date in ascending way
@app.get("/{remote_user_id}/conversations/{remote_conver_id}/message")
async def list_messages(remote_user_id, remote_conver_id):
    """Lista las conversaciones de un usuario específico"""
    manager = DBManagerInterface()
    
    messages = manager.get_conversation_messages_user(remote_user_id, remote_conver_id)
    return {"messages":messages}


@app.get("/{remote_user_id}/conversations/list/")
async def list_conversations(remote_user_id: str):
    """Lista las conversaciones de un usuario específico"""
    manager = DBManagerInterface()
    # remote_user_id="jorge"
    conver = manager.get_all_conversations_user(remote_user_id)
    return  {"conversations" : conver}

@app.post("/{remote_user_id}/conversations/message")
async def add_message(remote_user_id: str,  message_data: MessageData):
    manager = DBManagerInterface()
    result = manager.create_message(remote_user_id, message_data.conver_title, message_data.content, message_data.user_question)

    # if result.matched_count == 0:
    #     raise HTTPException(status_code=404, detail="Conversación no encontrada")
    
    return {"status": "ok"}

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