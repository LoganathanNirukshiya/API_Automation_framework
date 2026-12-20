
import requests


class APIClient:

    def __init__(self, base_url, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def _build_url(self, endpoint=""):
        if not endpoint:
            return self.base_url

        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def get(self, endpoint=""):
        return self.session.get(
            self._build_url(endpoint),
            timeout=self.timeout
        )

    def post(self, endpoint="", data=None):
        return self.session.post(
            self._build_url(endpoint),
            json=data,
            timeout=self.timeout
        )

    def put(self, endpoint="", data=None):
        return self.session.put(
            self._build_url(endpoint),
            json=data,
            timeout=self.timeout
        )

    def delete(self, endpoint=""):
        return self.session.delete(
            self._build_url(endpoint),
            timeout=self.timeout
        )
