from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId

from models.models import MessageData
# Models
# from api.no_sql.models.db import User

from db.controller.ln_db_controller import LNDBController 

# import debugpy

# # Permitir conexiones externas en el puerto 5678
# debugpy.listen(("0.0.0.0", 5690))
# print("Esperando a que el debugger se conecte...")

# Iniciamos las clases
app = FastAPI()
manager = LNDBController()

# Configuración de MongoDB
# Nota: He puesto 'mongodb' como host porque suele ser el nombre del servicio en el docker-compose
MONGO_URL = "mongodb://admin:tu_password_seguro@mongodb:27017/"
client = AsyncIOMotorClient(MONGO_URL)
db = client["chatbot_db"]
conversations_col = db["conversations"]

# --- ENDPOINTS ---
# The messages will be sorted by the date in ascending way
@app.get("/{remote_user_id}/conversations/{remote_conver_id}/message")
async def list_messages(remote_user_id, remote_conver_id):
    """Lista las conversaciones de un usuario específico"""
    
    messages = manager.get_conversation_messages_user(remote_user_id, remote_conver_id)
    return {"messages":messages}


@app.get("/{remote_user_id}/conversations/list")
async def list_conversations(remote_user_id: str):
    """Lista las conversaciones de un usuario específico"""
    
    conver = manager.get_all_conversations_user(remote_user_id)
    return  {"conversations" : conver}

@app.post("/{remote_user_id}/conversations/message")
async def add_message(remote_user_id: str,  message_data: MessageData):
    try:
        # Intentamos ejecutar la lógica del manager
        manager.create_message(
            remote_user_id, 
            message_data.conver_title, 
            message_data.content, 
            message_data.user_question
        )
        return {"status":"ok"}
    except Exception as e:
        # Capturamos cualquier error y lo mandamos en el JSON
        # Usamos HTTPException para que el código de estado sea 500 o 400
        raise HTTPException(
            status_code=500, 
            detail={
                "status": "error",
                "message": str(e)
            }
        )

@app.post("/{remote_user_id}/conversations/first_message")
async def add_first_message(remote_user_id: str,  message_data: MessageData):
    try:
        manager.create_first_message(remote_user_id, message_data.conver_title, message_data.content, message_data.user_question)
        return {"status":"ok"}
    except Exception as e:
        # Capturamos cualquier error y lo mandamos en el JSON
        # Usamos HTTPException para que el código de estado sea 500 o 400
        raise HTTPException(
            status_code=500, 
            detail={
                "status": "error",
                "message": str(e)
            }
        )


        


if __name__ == "__main__":
    import uvicorn
    # uvicorn.run(app, host="0.0.0.0", port=8001)
    uvicorn.run("api_conversations:app", host="0.0.0.0", port=8001, reload=False)
    
