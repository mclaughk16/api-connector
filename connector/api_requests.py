from collections import namedtuple
from enum import Enum

import requests
from config import settings

ENDPOINT_DETAILS = namedtuple("details", ["base_url", "field_name", "page_size"])

class EndpointType(Enum):

class APIConnector:
    """Manages barebones connection to API"""
    def __init__(self, api_url: str, client_id: str, client_secret: str) -> None:
        """
        Manages the connection and API calls to test API
        :param api_url: URL of the API (from environment)
        :param client_id:
        :param client_secret:
        """

        self.api_url = api_url
        self.client_id = client_id
        self.client_secret = client_secret

    def send_request(self, url_params: str) -> dict:
        """Handles get requests to API

        :param url_params: url path and parameters
        :return: response payload as dict
        """
        if url_params.startswith("/"):
            url_params = url_params.replace("/", "", 1)
        request_url = f"{self.api_url}{url_params}"
        response = requests.get(
            url=request_url,
            headers={
                "Accept": "application/json",
            }
        )
        return response.json()


def get_api_connector() -> APIConnector:
    """Get API connection info from envars"""

    api_url = settings.API_URL
    client_id = settings.CLIENT_ID
    client_secret = settings.CLIENT_SECRET
    return APIConnector(api_url, client_id, client_secret)

