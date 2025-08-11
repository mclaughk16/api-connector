
class APIConnector:
    """Manages connection to API"""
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