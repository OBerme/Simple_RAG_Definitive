# from fastapi import FastAPI

from fastapi import FastAPI, Response
import httpx


from controller.ln_core_controller import LNCoreController

from services.Files.fileManager import FileManager
# from GoogleGemini.googleGeminiFilesUploaderFinal import getResponseUsingFiles, evaluar_documentos, obtener_contenidos_y_combinar
# from services.OpenAIChatGPT.APIInterfaceCallable import getResponseUsingFiles, evaluar_documentos, obtener_contenidos_y_combinar
from services.OpenAIChatGPT.APIInterfaceCallableMockApp import getResponseUsingFiles, evaluar_documentos, obtener_contenidos_y_combinar
# # from OpenAIChatGPT.APIInterfaceCallableFilesVersion import getResponseUsingFiles

from services.OpenAIChatGPT.parser import get_json_model_response, get_list_links, get_list_response

#Librerias para conseguir los datos de las paginas
# from crawl.crawl_interface import get_links_to_folder, get_page_title
from services.webscraper.crawl.scraper import get_links_to_folder
from services.webscraper.crawl.metadata_extractor import generate_title_from_url

from services.webscraper.basicMarkdownAnaliticScraperFromUrls import scarpeMarkdownBasicInfo

import re
import json
import logging

from fastapi.middleware.cors import CORSMiddleware

logger = logging.getLogger(__name__)
logging.basicConfig(filename='api.log', level=logging.ERROR)
logging.basicConfig(filename='api.log', level=logging.INFO)

# Importamos los modelos de los servicios
from services.models.message import MessageData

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

output_file = "enlaces_extraidos"
folder_to_save = './documentos_guardados'


@app.get("/getResponseWithQuery")
async def getResponseWithQuery(query):
    json = None
    try:
        await getLinksFromQuery(query)
        links = await getListLinksFile()
        links = links[:3]

        print("Links: ", links)

        await getFilesFromUrlsFile(links)
        json = await uploadFiles2API(query, links)
        
        
    except Exception as error:
        print(error)
        logger.error(error)
        json = {
            "error":{
                "message" : "Ocurrio un problema dentro de la API " + str(error)
            }
        }
        
    return {"response":json}
    

#@app.get("/getLinksFromQuery")
async def getLinksFromQuery(query):
    await get_links_to_folder(query, output_file)
    return {"status": "Done"}

async def getListLinksFile():
    json_urls_path = "./" +  output_file + "/extracted_urls.json"
    urls = []
    with open(json_urls_path, 'r') as file:
        urls = json.load(file) # conseguimos solo los 5 links mas relevantes
    return urls

#@app.get("/getFilesFromUrlsFile")
async def getFilesFromUrlsFile(urls):
    await scarpeMarkdownBasicInfo(urls,folder_to_save)
    return {"status": "Done"}


#@app.get("/uploadFiles2API")
async def uploadFiles2API(query, links):
    instruccion_sistema = """
            Eres un analista de documentos experimentado.
            Tu tarea es estudiar los documentos proporcionados para informarte.
            Si los documentos no contienen información suficiente para responder, utiliza tu conocimiento general
            del tema para dar una respuesta completa, pero indica al final qué tipo de documentos se necesitan.

            # ¿CÓMO DEBE DE SER LA RESPUESTA?
            ## ESTILO DE LA RESPUESTA
            Tiene que ser lo más natural posible.

            ## COSAS QUE SE PUEDEN QUITAR DE LA SALIDA
            No hace falta que incluyas una breve introducción al usuario
            o un saludo o algo que no añada valor a la respuesta.
            Simplemente quiero que me des la respuesta directa al grano, sin datos superfluos.

            NO MENCIONES EN NINGÚN MOMENTO LOS DOCUMENTOS QUE TE HE PASADO.
            No explique algunos datos, como por
            ejemplo si el usuario te hacer una pregunta: "configurar los mínimos de mi stock".
            En este caso no se te pregunta nada sobre "qué es el stock".
            Otro ejemplo, si el usuario pregunta: "qué es el stock mínimo y cómo lo puedo configurar",
            ahí si que tienes que explicar por que el usu
            ario te lo pregunta.

            ## FORMATO DE LA RESPUESTA
            Quiero que como mínimo la respuesta sea de 512 palabras y como máximo sea de 1024 palabras.

            ### RESUMEN DE LA RESPUESTA
            Quiero que al final hagas un resumen entre 1 y 3 palabras.
            Separame el resumen, entre 1 y 3 palabras del texto principal con el siguiente patrón :"---------------". TIENEN QUE SER 15 - EN TOTAL


            ### LINKS DE CADA DOCUMENTO
            Y quiero que me incluyas los links de los documentos que se ajusten mejor y que has utilizado para responder al usuario.
            Y tiene que seguir el siguiente patrón para separar un :"@@@@@@@@@@@@@@@", TIENEN QUE SER 15 @ EN TOTAL
            TODOS LOS LINKS TIENEN QUE ESTAR SEPARADOS MEDIANTE UNA COMA, SIEMPRE. Por ejemplo: link1, link2, link3
            
            La respuesta final tiene que ser muy parecida a este ejemplo:
            "texto principal
            ---------------
            resumen en 1-3 palabras
            @@@@@@@@@@@@@@@
            link 1, link 2, link 3"
            IMPORTANTE: SIGUE SIEMPRE ÉSTA ESTRUCTURA Y NO HAGAS COSAS DIFERENTES. Ni metas una línea que ponga Resumen: ... ni nada por el estilo,
            SIGUE ESA ESTRUCTURA SIEMPRE.
            
            Aqui tienes un ejemplo para que te guies sobre como debería de ser una respuesta:
            
            Si quieres, te puedo ayudar a crear una plantilla de cálculo en tu hoja de cálculo o a orientar la configuración en tu ERP con ejemplos adaptados a tu catálogo.
            ---------------
            Punto de pedido
            @@@@@@@@@@@@@@@
            https://a3responde.wolterskluwer.com/es/s/article/como-crear-un-trabajador-autonomo, https://a3responde.wolterskluwer.com/es/s/article/como-hacer-una-afiliacion-de-un-trabajador-por-sistema-red, ...
        """

    list_files = FileManager.get_matrix_documents(folder_to_save)
    # print("List files: ", list_files )

    response= await getResponseUsingFiles(list_files, query, instruccion_sistema, links)
    # if DEBUG_MODE : logger.info(response)
    if DEBUG_MODE : print(response)

    FileManager.deleteAllFiles(folder_to_save)
    
    delegate_get_title_url = lambda url: generate_title_from_url(url)
    response_json = get_json_model_response(response, delegate_get_title_url)
    
    return response_json


@app.get("/{remote_user_id}/conversations/{remote_conver_id}/message")
async def list_messages(remote_user_id, remote_conver_id):
    """Lista las conversaciones de un usuario específico"""
    manager = DBManagerInterface()
    
    messages = manager.get_conversation_messages_user(remote_user_id, remote_conver_id)
    return {"messages":messages}


@app.get("/{remote_user_id}/conversations/list/")
async def list_conversations(remote_user_id: str):
    """Lista las conversaciones de un usuario específico"""
    
    response = lnCoreContro.list_conversations(remote_user_id)
    # remote_user_id="jorge"
    # conver = manager.get_sall_conversations_user(remote_user_id)
    return  {"conversations" : response}

@app.post("/{remote_user_id}/conversations/message")
async def add_message(remote_user_id: str,  message_data: MessageData):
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
        return Response(
            content=response.content,
            status_code=response.status_code,
            media_type="application/json"
        )





