import pytest

from config.config import BASE_URL, TIMEOUT
from utils.api_client import APIClient


@pytest.fixture
def api_client():

    client = APIClient(BASE_URL, TIMEOUT)

    yield client

    client.session.close()