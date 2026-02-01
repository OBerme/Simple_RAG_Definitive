USERS_DB = "users"
USER_DB_USER_ID = "_id"
REMOTE_USER_ID = "remoteId"

class DBUserController:
    
    def __init__(self, db):
        self.db = db
        
    def exists_user(self, remote_id):
        user = self.db.users.find_one({REMOTE_USER_ID: remote_id})
        
        # Si 'user' no es None, es que existe
        return user is not None
    
    #Pre: the user should exists in the database
    #Post: it will return the db_name of the conversations of the user
    def get_conver_db_name(self, remote_user_id, get_conver_db_name_user_id):
        user = self.get_user_by_remote_id(remote_user_id)
        return get_conver_db_name_user_id(user[USER_DB_USER_ID])
    
    def get_user_by_remote_id(self, remote_id: str):
        """
        Busca un usuario en la base de datos usando su identificador remoto.
        """
        # Buscamos en la colección 'users' el campo 'remote_id' o 'remoteId'
        # Asegúrate de que el nombre del campo coincida con el de tu base de datos
        user = self.db[USERS_DB].find_one({REMOTE_USER_ID: remote_id})
        
        # if user:
        # #     # Convertimos el _id de Mongo a string para evitar líos en el JSON
        #     # user["_id"] = str(user["_id"])
        #     return user
        
        return user
    
    def get_or_create_user(self, remote_id):
        """
        Busca al usuario por su remoteId y devuelve el documento completo
        (incluyendo el _id generado por MongoDB).
        """
        clean_remote_id = remote_id.strip()
        
        # Upsert: Si no existe, lo crea. Si existe, lo devuelve.
        user = self.db.users.find_one_and_update(
            {"remoteId": clean_remote_id},
            {"$setOnInsert": {"remoteId": clean_remote_id}},
            upsert=True,
            return_document=True
        )
        return user

    def get_or_create_user(self, remote_id):
        """
        Busca al usuario por su remoteId y devuelve el documento completo
        (incluyendo el _id generado por MongoDB).
        """
        clean_remote_id = remote_id.strip()
        
        # Upsert: Si no existe, lo crea. Si existe, lo devuelve.
        user = self.db.users.find_one_and_update(
            {"remoteId": clean_remote_id},
            {"$setOnInsert": {"remoteId": clean_remote_id}},
            upsert=True,
            return_document=True
        )
        return user

    def exists_user(self, remote_id: str) -> bool:
        """
        Comprueba si un usuario existe en la base de datos.
        Devuelve True si existe, False si no (o si hay un error).
        """
        if not remote_id:
            return False

        clean_id = remote_id.strip()

        try:
            # Buscamos solo el _id para que la consulta sea ultra rápida
            # Si encuentra algo, devolverá un dict solo con el _id. Si no, None.
            user = self.db.users.find_one(
                {"remoteId": clean_id}, 
                {"_id": 1}
            )
            
            # Convertimos el resultado a booleano (None -> False, dict -> True)
            return user is not None

        except PyMongoError as e:
            logger.error(f"Error al comprobar existencia del usuario {clean_id}: {e}")
            return False