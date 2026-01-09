from db.conversation.message.database import MessageManager


class DBManagerInterface:
    def __init__(self, connection_string, db_name):
        self.db_manager = MessageManager(connection_string, db_name)
        
    def create_message(self, remote_user_id, remote_conver_id, content, user_question, msg_type='text'):
        conver = None
        conver_id = None
        
        user = self.db_manager.get_or_create_user(remote_user_id)
        user_id = user["_id"]
        # numConver = user["numConver"]+1
        
        
        db_conver = self.db_manager.get_conver_db_name_user_id(user_id)
        exists_conver = self.db_manager.exist_conversation(remote_conver_id, db_conver)
        if exists_conver:
            conver = self.db_manager.get_conversation(remote_conver_id, db_conver)
            conver_id = conver["_id"]
        else:
            # self.db_manager.update_num_conver_user(remote_user_id, numConver)
            conver = self.db_manager.create_conversation( db_conver, remote_conver_id)
            conver_id = conver["_id"]
            
        self.append_message_2_conver(conver_id, content, msg_type,db_conver, remote_conver_id, exists_conver, user_question)
    
    def append_message_2_conver(self,conver_id, response, msg_type, db_conver,remote_conver_id, exists_conver, question):
        db_name_message = self.db_manager.get_message_db_name(conver_id)
        self.db_manager.create_message(db_name_message, response, msg_type, question)
        
        self.db_manager.on_message_append_2_conver(db_conver,remote_conver_id, exists_conver)
    
    
    def get_all_conversations_user(self, remote_user_id):
        conver = []
        if self.db_manager.exists_user(remote_user_id):
            db_conver = self.db_manager.get_conver_db_name(remote_user_id)
            conver = self.db_manager.get_conversations(db_conver)
            
            
        return conver