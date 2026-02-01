
import json

# Importamos los modelos de los servicios
from services.models.message import MessageData
from controller.persistencia.ln_persistencia import LNPersistencia

from services.Files.fileManager import FileManager
from services.OpenAIChatGPT.parser import get_json_model_response

# Call to APIS
# from GoogleGemini.googleGeminiFilesUploaderFinal import getResponseUsingFiles, evaluar_documentos, obtener_contenidos_y_combinar
from services.OpenAIChatGPT.APIInterfaceCallable import getResponseUsingFiles
# from services.OpenAIChatGPT.APIInterfaceCallableMockApp import getResponseUsingFiles
# # from OpenAIChatGPT.APIInterfaceCallableFilesVersion import getResponseUsingFiles


#Librerias para conseguir los datos de las paginas
# from crawl.crawl_interface import get_links_to_folder, get_page_title
from services.webscraper.crawl.scraper import get_links_to_folder
from services.webscraper.crawl.metadata_extractor import generate_title_from_url

from services.webscraper.basicMarkdownAnaliticScraperFromUrls import scarpeMarkdownBasicInfo

OUTPUT_FILE = "enlaces_extraidos"
FOLDER_TO_SAVE = './documentos_guardados'
DEBUG_MODE = False

MAX_URLS = 5


SYSTEM_INSTRUCTIONS = """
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
            TODOS LOS LINKS TIENEN QUE ESTAR SEPARADOS MEDIANTE UNA COMA, SIEMPRE. Por ejemplo: link1, link2, link3. 
            LOS LINKS NO SE PUDEN REPETIR, SOLO SE PUEDEN PONER UNA VEZ
            
            La respuesta final tiene que ser muy parecida a este ejemplo:
            "texto principal
            ---------------
            resumen en 1-3 palabras
            @@@@@@@@@@@@@@@
            link 1, link 2, link 3"
            IMPORTANTE: SIGUE SIEMPRE ÉSTA ESTRUCTURA Y NO HAGAS COSAS DIFERENTES. Ni metas una línea que ponga Resumen: ... ni nada por el estilo,
            SIGUE ESA ESTRUCTURA SIEMPRE.
            MUY IMPORTANTE, NO AÑADAS NADA MÁS AL FINAL. ME REFIERO, ten un apartado que contenga el texto principal, otro con el resumen de 1 a 3 palabras y como último los linsk, ES MUY IMPORTANTE QUE NO TE SALGAS DE ESTA ESTRUCTURA, SIGUELA SIEMPRE.
            
            Aqui tienes un ejemplo para que te guies sobre como debería de ser una respuesta:
            
            Si quieres, te puedo ayudar a crear una plantilla de cálculo en tu hoja de cálculo o a orientar la configuración en tu ERP con ejemplos adaptados a tu catálogo.
            ---------------
            Punto de pedido
            @@@@@@@@@@@@@@@
            https://a3responde.wolterskluwer.com/es/s/article/como-crear-un-trabajador-autonomo, https://a3responde.wolterskluwer.com/es/s/article/como-hacer-una-afiliacion-de-un-trabajador-por-sistema-red, ...
        """

class LNCoreController:
    
    def __init__(self):
        self.lnPersis = LNPersistencia()
    
    async def getLinksFromQuery(self, query):
        await get_links_to_folder(query, OUTPUT_FILE)
        return {"status": "Done"}

    async def getListLinksFile(self):
        json_urls_path = "./" +  OUTPUT_FILE + "/extracted_urls.json"
        urls = []
        with open(json_urls_path, 'r') as file:
            urls = json.load(file) 
            
        if len(urls) > MAX_URLS :
            urls = urls[:MAX_URLS]
        return urls # select the firts 5 links of the documents

    async def getFilesFromUrlsFile(self, urls):
        await scarpeMarkdownBasicInfo(urls, FOLDER_TO_SAVE)
        return {"status": "Done"}
    
    async def uploadFiles2API(self, query,  links, instruccion_sistema, list_files):

        response= await getResponseUsingFiles(list_files, query, instruccion_sistema, links)
        if DEBUG_MODE : print(response)
        
        delegate_get_title_url = lambda url: generate_title_from_url(url)
        response_json = get_json_model_response(response, delegate_get_title_url)
        
        return response_json

    def get_full_answer(self, response_json):
        
        links = response_json['links']
        
        full_answer = f"{response_json['answer']}"
        if len(links) > 0:
            full_answer += "\n\n**Enlaces de interés:**\n\n"
            for link in links:
                full_answer += f"📄 [{link.get('title')}]({link.get('raw_link')})\n\n"
        return full_answer
    
    
    
    # When the conversation already exists
    async def get_response_answer_2_conversation(self, query, remote_user_id, remote_conver_id):
        final_response = await self.get_response_answer(query)
        
        messageData = MessageData(
            content=final_response["answer"],
            msg_type="text",
            user_question=query,
            conver_title=remote_conver_id
        )
        
        await self.add_message(remote_user_id, messageData)
        
        return final_response
    
    # When there is a new conversation
    async def get_response_answer_new_conversation(self, query, remote_user_id):
        final_response = await self.get_response_answer(query)
        
        messageData = MessageData(
            content=final_response["answer"],
            msg_type="text",
            user_question=query,
            conver_title=final_response["chat_title"]
        )
        
        await self.add_first_message(remote_user_id, messageData)
        
        return final_response
    
    async def get_response_answer(self, query):
        await self.getLinksFromQuery(query)
        links = await self.getListLinksFile()

        if DEBUG_MODE : print("Links: ", links)

        await self.getFilesFromUrlsFile(links)
        list_files = FileManager.get_matrix_documents(FOLDER_TO_SAVE)
        
        response_json = await self.uploadFiles2API(query, links, SYSTEM_INSTRUCTIONS, list_files)

        # print("List files: ", list_files )
        
        full_answer = self.get_full_answer(response_json)
        
        FileManager.deleteAllFiles(FOLDER_TO_SAVE)
        
        return {
            "answer":full_answer,
            "chat_title": response_json["chat_title"]
        }
        
    async def add_message(self, remote_user_id: str,  message_data: MessageData):
        return await self.lnPersis.add_message(remote_user_id, message_data)
    
    async def add_first_message(self, remote_user_id: str,  message_data: MessageData):
        return await self.lnPersis.add_first_message(remote_user_id, message_data)
    
    async def list_messages(self, remote_user_id, remote_conver_id):
        return await self.lnPersis.list_messages( remote_user_id, remote_conver_id)

    async def list_conversations(self, remote_user_id: str):
        return await self.lnPersis.list_conversations(remote_user_id)

    async def add_message(self, remote_user_id: str,  message_data: MessageData):
        return await self.lnPersis.add_message(remote_user_id, message_data)
