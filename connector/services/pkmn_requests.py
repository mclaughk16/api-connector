from connector import api_requests

def get_pokemon_by_id(id: int):
    params = f"pokemon/{id}"
    connector = api_requests.get_api_connector()
    return connector.send_request(params)

def get_all_pokemon():
    params = f"pokemon/"
    connector = api_requests.get_api_connector()
    return connector.send_request(params)

def get_evo_chain(id: int):
    params = f"evolution-chain/{id}"
    connector = api_requests.get_api_connector()
    return connector.send_request(params)

def get_berry_by_id(id: int, response_schema=None):
    params = f"berry/{id}"
    connector = api_requests.get_api_connector()
    return connector.send_request(params)

def get_resources():
    params = f""
    connector = api_requests.get_api_connector()
    return connector.send_request(params)