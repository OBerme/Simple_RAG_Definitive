import json

class DBMessageModelTools:
    @staticmethod
    def get_json_data_from_raw(raw_data):
        data_format = {
            "user_question": raw_data["question"],
            "response": raw_data["response"]
        }
        
        return data_format
    
    @staticmethod
    def convert_messages_from_raw_data(list_raw_data):
        messages_formated = []
        for next_raw_data in list_raw_data:
            messages_formated.append(DBMessageModelTools.get_json_data_from_raw(next_raw_data))
        return messages_formated
    