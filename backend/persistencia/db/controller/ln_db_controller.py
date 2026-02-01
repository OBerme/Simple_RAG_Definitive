from .message.message_controller import DBMessageController
from db.models.message.message_model import DBMessageModelTools

from .conversation.conver_controller import DBConversationController
from db.models.conversation.conversation_model import DBConversationModelTools

from db.controller.user.user_controller import DBUserController
from db.db_manager_connector import DBManagerConnector

MONGO_URL= "mongodb://admin:tu_password_seguro@mongodb:27017/"
MONGO_DEFAULT_DB = "mi_chat_app"

class LNDBController:
    
    def __init__(self):
        self.db = DBManagerConnector.get_db_instance(MONGO_URL, MONGO_DEFAULT_DB)
        self.db_message_controller = DBMessageController(self.db)
        self.db_user_controller = DBUserController(self.db)
        self.db_conversation_controller = DBConversationController(self.db)
        
    def get_db_conver(self,remote_user_id):
        user = self.db_user_controller.get_or_create_user(remote_user_id)
        user_id = user["_id"]
        # numConver = user["numConver"]+1
        
        
        return self.db_conversation_controller.get_conver_db_name_user_id(user_id)
    
    # Enables the user to create the first message in the conversation
    def create_first_message(self, remote_user_id, remote_conver_id, content, user_question, msg_type='text'): 
        conver = None
        conver_id = None
        
        user = self.db_user_controller.get_or_create_user(remote_user_id)
        user_id = user["_id"]
        
        db_conver = self.get_db_conver(remote_user_id)
        exists_conver = self.db_conversation_controller.exist_conversation(remote_conver_id, db_conver)   
        if not exists_conver:
            conver = self.db_conversation_controller.create_conversation( db_conver, remote_conver_id)
            conver_id = conver["_id"]
            self.append_message_2_conver(conver_id, content, msg_type,db_conver, remote_conver_id, exists_conver, user_question)
        else:
            raise ValueError("Existe la conversacion")
    
    # Enables the user to append a new message to the conversation
    def create_message(self, remote_user_id, remote_conver_id, content, user_question, msg_type='text'):
        conver = None
        conver_id = None
        # numConver = user["numConver"]+1
        
        if not self.db_user_controller.exists_user(remote_user_id):
            raise ValueError("No existe el usuario")
        
        db_conver = self.get_db_conver(remote_user_id)
        exists_conver = self.db_conversation_controller.exist_conversation(remote_conver_id, db_conver)
        if exists_conver:
            conver = self.db_conversation_controller.get_conversation(remote_conver_id, db_conver)
            conver_id = conver["_id"]
            self.append_message_2_conver(conver_id, content, msg_type,db_conver, remote_conver_id, exists_conver, user_question)
        else:
            raise ValueError("No existe la conversacion")
            # self.db_manager.update_num_conver_user(remote_user_id, numConver)
           
            
        self.append_message_2_conver(conver_id, content, msg_type,db_conver, remote_conver_id, exists_conver, user_question)
    
    def append_message_2_conver(self,conver_id, response, msg_type, db_conver,remote_conver_id, exists_conver, question):
        db_name_message = self.db_message_controller.get_message_db_name(conver_id)
        self.db_message_controller.create_message(db_name_message, response, msg_type, question)
        
        self.on_message_append_2_conver(db_conver,remote_conver_id, exists_conver)
    
    #Public method
    #Pre
    #Post
    def get_all_conversations_user(self, remote_user_id):
        conver = []
        if self.db_user_controller.exists_user(remote_user_id):
            get_user_id_callback = lambda remote_user_id: self.db_conversation_controller.get_conver_db_name_user_id(remote_user_id)
            db_conver = self.db_user_controller.get_conver_db_name(remote_user_id, get_user_id_callback)
            raw_conver = self.db_conversation_controller.get_conversations(db_conver)
            conver = DBConversationModelTools.convert_conversations_from_raw_data(raw_conver)
        return conver
    
    
    #Public method
    #Pre
    #Post it will return all the messages from a conversation. It will change the data 
    # of each message.
    # If the user doesn't exists or the  conversation doesn't exists it will return a empty list of messages 
    def get_conversation_messages_user(self, remote_user_id, remote_conver_id):
        messages = []
        if self.db_user_controller.exists_user(remote_user_id):
            db_conver = self.get_db_conver(remote_user_id)
            
            if self.db_conversation_controller.exist_conversation(remote_conver_id, db_conver):
                conver = self.db_conversation_controller.get_conversation(remote_conver_id, db_conver)
                raw_messages_cursor = self.db_message_controller.get_messages_from_conversation_user(conver)
                
                raw_messages = self.db_message_controller.transform_messages_2_valid_json_format(raw_messages_cursor)
                messages = DBMessageModelTools.convert_messages_from_raw_data(raw_messages)
                
        return messages
    
    def on_message_append_2_conver(self, db_name_conver, remote_conver_id, exists_conver):
        if exists_conver:
            self.db_conversation_controller.update_conver_values( db_name_conver, remote_conver_id)