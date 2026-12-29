import requests


class ApiService:

    def __init__(self, base_url: str):

        self.base_url = base_url.rstrip("/")

        self.headers = {
            "Accept": "application/json"
        }

    def get(self, endpoint: str):

        url = (
            f"{self.base_url}/"
            f"{endpoint.lstrip('/')}"
        )

        response = requests.get(
            url,
            headers=self.headers,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    def post(self, endpoint: str, data: dict):

        url = (
            f"{self.base_url}/"
            f"{endpoint.lstrip('/')}"
        )

        response = requests.post(
            url,
            json=data,
            headers=self.headers,
            timeout=10
        )

        response.raise_for_status()

        return response.json()