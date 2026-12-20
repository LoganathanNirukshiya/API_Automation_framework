import requests


class APIClient:

    def __init__(self, base_url, timeout=10):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()

    def get(self, endpoint=""):
        return self.session.get(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout
        )

    def post(self, endpoint="", data=None):
        return self.session.post(
            f"{self.base_url}{endpoint}",
            json=data,
            timeout=self.timeout
        )

    def put(self, endpoint="", data=None):
        return self.session.put(
            f"{self.base_url}{endpoint}",
            json=data,
            timeout=self.timeout
        )

    def delete(self, endpoint=""):
        return self.session.delete(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout
        )