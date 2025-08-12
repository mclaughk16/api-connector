import json
from services import pkmn_requests

"""def get_pokemon_by_id(id: int):
    params = f"pokemon/{id}"
    request_url = f"{settings.API_URL}{params}"
    response = requests.get(
        url=request_url,
        headers={
            "Accept": "application/json",
        }
    )
    return response.json()

"""

"""Get method for fetching list of available endpoints and associated urls
    request = pkmn_requests.get_resources()
    print(request)
    all_url_params = request.keys()
    print(all_url_params)"""

if __name__ == "__main__":
    request = pkmn_requests.get_resources()
    print(json.dumps(request, indent=4))

