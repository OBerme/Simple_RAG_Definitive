import requests
from services.models.message import MessageData
import httpx

from fastapi import Response

CONVERSATIONS_API_URL = "http://persistencia:8001"
class Persistencia:
    def get_response(self, response):
        return Response(
                content=response.content,
                status_code=response.status_code,
                media_type="application/json"
            )
    
    async def list_messages(self, remote_user_id, remote_conver_id):
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{CONVERSATIONS_API_URL}/{remote_user_id}/conversations/{remote_conver_id}/message")
              
            return self.get_response(response)
       

    async def list_conversations(self, remote_user_id: str):
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{CONVERSATIONS_API_URL}/{remote_user_id}/conversations/list")
                
            return self.get_response(response)

    async def add_message(self, remote_user_id: str,  message_data: MessageData):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                # f"{CONVERSATIONS_API_URL}/{user_id}conversations/list",
                f"{CONVERSATIONS_API_URL}/{remote_user_id}/conversations/message",
                json={
                    "content": message_data.content,
                    "user_question": message_data.user_question,
                    "msg_type": "text",
                    "conver_title": message_data.conver_title
                }
            )
            return self.get_response(response)
        
    async def add_first_message(self, remote_user_id: str,  message_data: MessageData):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                # f"{CONVERSATIONS_API_URL}/{user_id}conversations/list",
                f"{CONVERSATIONS_API_URL}/{remote_user_id}/conversations/first_message",
                json={
                    "content": message_data.content,
                    "user_question": message_data.user_question,
                    "msg_type": "text",
                    "conver_title": message_data.conver_title
                }
            )
            return self.get_response(response)
