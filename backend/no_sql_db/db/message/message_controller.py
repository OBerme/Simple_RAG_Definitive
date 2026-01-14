class DBMessageController:
    def __init__(self,db):
        self.db = db
        
    def get_all_conversations_user(self, remote_user_id):
        conver = []
        if self.db_manager.exists_user(remote_user_id):
            db_conver = self.db_manager.get_conver_db_name(remote_user_id)
            conver = self.db_manager.get_conversations(db_conver)
            
            
        return conver
    
    def get_all_messages_conversations_user(self, remote_user_id, remote_conver_id):
        db_conver = self.db_manager.get_conver_db_name(remote_user_id)
        return self.db_manager.get_conversations(db_conver)
            
    def get_message_db_name(self, conver_id):
        return f"{conver_id}_message"