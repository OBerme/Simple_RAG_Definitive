import json

class DBConversationModelTools:
    @staticmethod
    def get_json_data_from_raw(raw_data):
        #     {
        #     "_id": "69689c98b729085789489257",
        #     "remote_id": "prueba_title",
        #     "updatedAt": "2026-01-15T07:54:10.779000",
        #     "status": "active"
        # },
        data_format = {
            "id": raw_data["remote_id"],
            "title": raw_data["remote_id"]
        }
        return data_format
    
    @staticmethod
    def convert_conversations_from_raw_data(list_raw_data):
        convesations_formated = []
        for next_raw_data in list_raw_data:
            convesations_formated.append(DBConversationModelTools.get_json_data_from_raw(next_raw_data))
        return convesations_formated
    