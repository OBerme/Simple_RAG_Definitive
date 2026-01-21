from datetime import datetime
class DBMessageController:
    def __init__(self,db):
        self.db = db
        
    #Pre: conver will be the raw conversation object 
    #Post: it will return the messages cursor/iterator of the conversations
    def get_messages_from_conversation_user(self, conver, page_limit=20):
        db_message_name = self.get_message_db_name(conver["_id"])
        return self.db[db_message_name].find({}).limit(page_limit)
    
    def transform_messages_2_valid_json_format(self, raw_messages_iterator):
        messages = []
        for message in raw_messages_iterator:
            message["_id"] = str(message["_id"]) # messageertimos ObjectId a string para el frontend
            
            messages.append(message)
            
        return messages
    
    
    
    def get_conversations_user(self, exists_user_callback, remote_user_id):
        conver = []
        if exists_user_callback(remote_user_id):
            db_conver = self.db_manager.get_conver_db_name(remote_user_id)
            conver = self.db_manager.get_conversations(db_conver)
            
            
        return conver
    
    
    def get_all_conversations_user(self, exists_user_callback, remote_user_id):
        conver = []
        if exists_user_callback(remote_user_id):
            db_conver = self.db_manager.get_conver_db_name(remote_user_id)
            conver = self.db_manager.get_conversations(db_conver)
            
        return conver
    
    def get_all_messages_conversations_user(self, db_conver, remote_conver_id):
        db_conver = self.db_manager.get_conver_db_name(remote_user_id)
        return self.db_manager.get_conversations(db_conver)
            
    def get_message_db_name(self, conver_id):
        return f"{conver_id}_message"
    
    
    def create_message(self, db_name, content, msg_type, question):
        message_doc = {
            "question":question,
            "response": content.strip(),
            "createdAt": datetime.utcnow(),
            "type": msg_type,
        }
        
        result = self.db[db_name].insert_one(message_doc)
        
        return result