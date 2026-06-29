import streamlit as st
import requests
import traceback  
from datetime import datetime
import os
# from API.APIParser import get_list_response

DEBUG_MODE = True
DEBUG_MODE_RESPONSE = False

# --- Configuración de URLs ---
# URL de tu API original (la que procesa el prompt)
# API_URL = "http://api-chatgpt:8000"
API_URL = "http://172.17.0.1:8000"

# URL de la nueva API para guardar conversaciones en MongoDB
# Asumimos que correrá en el puerto 8001 localmente
# CONVERSATIONS_API_URL = "http://db-backend:8001"
CONVERSATIONS_API_URL = API_URL
# REMOTE_USER_ID = "oscar"
REMOTE_USER_ID = os.environ.get("USER_ID", "demo")


def query_url(remote_user_id, remote_conver_id):
    return f"{API_URL}/{remote_user_id}/{remote_conver_id}/getResponseWithQuery"

def new_conversation_query_url(remote_user_id):
    return f"{API_URL}/{remote_user_id}/getResponseWithQuery"

def get_conversations():
    try:
        response = requests.get(f"{CONVERSATIONS_API_URL}/{REMOTE_USER_ID}/conversations/list")
        return response.json()["conversations"] if response.status_code == 200 else []
    except:
        return []

def make_query(remote_user_id, prompt):
    response = ""
    remote_conver_id = st.session_state.current_conversation_id
    if remote_conver_id :
        response = requests.post(query_url(remote_user_id, remote_conver_id),
                                 params={"query": prompt, "remote_conver_id":remote_conver_id})
    else:
        response = requests.post(new_conversation_query_url(remote_user_id), params={"query": prompt})
    return response

def get_user_message(raw_message):
    return {"role": "user", "content": raw_message["user_question"] }
    
def get_system_user_response_message(raw_message):
    return {"role": "assistant", "content": raw_message["response"] }

def load_messages_from_db(conversation_id, user_id):
    messages = []
    try:
        response = requests.get(f"{CONVERSATIONS_API_URL}/{user_id}/conversations/{conversation_id}/message")
        
        if response.status_code == 200:
            raw_messages = response.json()["messages"]
            for next_raw_message in raw_messages:
                messages.append(get_user_message(next_raw_message))
                messages.append(get_system_user_response_message(next_raw_message))
            
    except:  messages = []
    return messages


# --- Gestión del Estado de la Sesión ---

# current_conversation_id será None al inicio (Estado de "Chat Nuevo")
if "current_conversation_id" not in st.session_state:
    st.session_state.current_conversation_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Sidebar ---

with st.sidebar:
    st.title('🤖💬 Chatbot a3responde')
    
    # Al pulsar "Nuevo Chat", simplemente reseteamos el estado a None (puntero a chat nuevo)
    if st.button("➕🚀 Nueva conversacion", use_container_width=True):
        
        st.session_state.current_conversation_id = None
        st.session_state.title = None
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader("Historial")
    for chat in get_conversations():
        if st.button(f"💬 {chat['title']}", key=chat["id"], use_container_width=True):
            st.session_state.current_conversation_id = chat["id"]
            st.session_state.title = chat['title']
            st.session_state.messages = load_messages_from_db(chat["id"], REMOTE_USER_ID)
            st.rerun()

# CASO 1: Chat nuevo y vacío (Estado inicial tras dar al botón "Nueva conversación")
if st.session_state.current_conversation_id is None and not st.session_state.messages:
    st.title("🚀 Nueva Conversación")
    st.info("Escribe tu primera pregunta abajo para comenzar.")

# CASO 2: Chat con título (Conversaciones del historial o ya iniciadas)
elif "title" in st.session_state and st.session_state.title:
    st.title(st.session_state.title)
    
# Mostrar mensajes existentes
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
# Input del usuario
if prompt := st.chat_input("¿En qué puedo ayudarte?"):
    
    # Añadimos y mostramos el mensaje del usuario inmediatamente
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Respuesta del Asistente
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        try:
            response = make_query(REMOTE_USER_ID,prompt)
           
            
            if DEBUG_MODE_RESPONSE : st.write(response)
            
            data = (response.json())['response']
            if 'error' not in data :
                answer = data['answer'] # Aprovechamos para limpiar los \n
                title = data['chat_title']
                
                
                # answer= "esto seria la respuesta del texto"
                # links=["link 1", "link 2", "link 3"]
                # title="nombre del chat"
                
                # st.session_state.messages.append({"role": "assistant", "content": response}) # mostrar código de resultado
                
                
                # # Formatear la respuesta final
                # full_answer = f"{answer}"
                message_placeholder.markdown(answer)
                
                # --- GESTIÓN DE BASE DE DATOS ---
                if st.session_state.current_conversation_id is None:
                    # Si es nuevo, creamos la conversación con el título de la IA
                    
                    st.session_state.current_conversation_id = title
                    st.session_state.title = title
                        
                
                # Guardar en memoria y DB
                # save_message_to_db(REMOTE_USER_ID, prompt, full_answer, title)
                st.session_state.messages.append({"role": "assistant", "content": answer})
                
                # Forzamos rerun para que el título de la página se actualice arriba
                st.rerun()
            else:
                st.write(data['error']['message'])
                
        except Exception as e:
            if DEBUG_MODE:
                # Capturamos el error completo
                error_detallado = traceback.format_exc()
                
                # Lo imprimimos en la consola/terminal para que tú lo veas
                print(error_detallado)
                
                # En Streamlit, puedes mostrarlo en un desplegable para que no ensucie la UI
                with st.expander("Ver detalles del error"):
                    st.code(error_detallado)
                
                message_placeholder.error(f"Error: {e}")
                
            else:
                message_placeholder.error(f"Error: {e}")
# else:
#     if "title" not in st.session_state or st.session_state.title is None:
# st.title("WEB EN MANTENIMIENTO!!!!!")
# st.write("Los resultados de la web están siendo testeados. Si quiere probar la versión definitiva escriba a Óscar Bermejo Domínguez https://teams.microsoft.com/l/chat/48:notes/conversations?context=%7B%22contextType%22%3A%22chat%22%7D")


    