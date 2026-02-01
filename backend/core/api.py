# from fastapi import FastAPI

from fastapi import FastAPI



from controller.ln_core_controller import LNCoreController

import re
import json
import logging

from fastapi.middleware.cors import CORSMiddleware

logger = logging.getLogger(__name__)
logging.basicConfig(filename='api.log', level=logging.ERROR)
logging.basicConfig(filename='api.log', level=logging.INFO)

# Importamos los modelos de los servicios

CONVERSATIONS_API_URL = "http://persistencia:8001"

DEBUG_MODE = True

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    # allow_origins=["https://your-streamlit-app.streamlit.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

lnCoreContro = LNCoreController()

@app.get("/{remote_user_id}/{remote_conver_id}/getResponseWithQuery")
async def getResponseWithQueryConver(query, remote_user_id, remote_conver_id):
# json = ""
# try:                                                             
    json = await lnCoreContro.get_response_answer_2_conversation(query, remote_user_id, remote_conver_id)
# except Exception as error:
#     print(error)
#     logger.error(error)
#     json = {
#         "error":{
#             "message" : "Ocurrio un problema dentro de la API " + str(error)
#         }
#     }
    
    return {"response":json}
    

@app.get("/{remote_user_id}/getResponseWithQuery")
async def getResponseWithQuery(query, remote_user_id):
    json = ""
    try:   
        json = await lnCoreContro.get_response_answer_new_conversation(query, remote_user_id)
    except Exception as error:
        print(error)
        logger.error(error)
        json = {
            "error":{
                "message" : "Ocurrio un problema dentro de la API " + str(error)
            }
        }
        
    return {"response":json}
    

@app.get("/{remote_user_id}/conversations/{remote_conver_id}/message")
async def list_messages(remote_user_id, remote_conver_id):    
    messages = await lnCoreContro.list_messages(remote_user_id, remote_conver_id)
    return messages


@app.get("/{remote_user_id}/conversations/list")
async def list_conversations(remote_user_id: str):
    response = await lnCoreContro.list_conversations(remote_user_id)
    return  response

# @app.post("/{remote_user_id}/conversations/message")
# async def add_message(remote_user_id: str,  message_data: MessageData):
#     response = await lnCoreContro.add_message(remote_user_id, message_data)
#     return response





