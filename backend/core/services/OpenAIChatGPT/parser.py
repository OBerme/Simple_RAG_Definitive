SPLIT_KEY_STR = '-'
SPLIT_KEY_SEPA_MAX_QUANTI = 15
SPLIT_KEY_SEPA_MIN_QUANTI = 10

SPLIT_LINKS_PATTERN = '@'
SPLIT_LINKS_MAX_QUANTI = 15
SPLIT_LINKS_MIN_QUANTI = 10

SPLIT_LINKS_SEPARATOR = ','

DEBUG_MODE = True

from services.OpenAIChatGPT.matcher import MatcherTool
MATCHER = MatcherTool()

def clean_response_str(response):
    response = response.replace('\n', '')
    return response.strip()
    

def get_list_response(response):
    global MATCHER
    sum_up = ""
    split_links = ""
    
    try:
         
        split_key_pattern = MATCHER.find_best_pattern(response, SPLIT_KEY_STR, SPLIT_KEY_SEPA_MAX_QUANTI, SPLIT_KEY_SEPA_MIN_QUANTI)
        split_sum_up = response.split(split_key_pattern, 2)
        sum_up = split_sum_up[1]
        
        split_links_pattern = MATCHER.find_best_pattern(sum_up, SPLIT_LINKS_PATTERN, SPLIT_LINKS_MAX_QUANTI, SPLIT_LINKS_MIN_QUANTI)
        split_links = sum_up.split(split_links_pattern,2)
                    
        return [ split_sum_up[0], split_links[0], split_links[1]]
    except :
        return [ response, "", ""]
        # return [ split_sum_up[0]]


def get_list_links(links):
    final_links = None
    try:
        final_links = links.split(SPLIT_LINKS_SEPARATOR)
    except:
        print("Ocurrio un error interno a la hora de separar los links")
        final_links = links
    return final_links


# Pre: get_title_url es un delegado una funcion que va conseguir a traves de una url un titulo
def get_json_model_response(response, get_title_url):
    response_parsed = get_list_response(response)
    answer = response_parsed[0]
    new_chat_title = clean_response_str(response_parsed[1]) # El título que viene de la IA
    raw_links = get_list_links(clean_response_str(response_parsed[2].replace('@', '')))
    
    links = [ {"raw_link" : next_raw_link , "title" : get_title_url(next_raw_link)} for next_raw_link in raw_links]
    
    return {
        "answer": answer, 
        "chat_title": new_chat_title, 
        "links": links
    }
    