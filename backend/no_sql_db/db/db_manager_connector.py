from pymongo import MongoClient,ASCENDING
#Pre: 
#Post: 
class DBManagerConnector:
    @staticmethod
    def get_db_instance(connection_string, db_name):
        client = MongoClient(connection_string)
        
        db = client[db_name]
        
        db.users.create_index([("remoteId", ASCENDING)], unique=True)
        return client[db_name]