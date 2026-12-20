
from uuid import uuid4


def test_create_person_without_first_name(api_client):
    """Verify API behavior when first name is missing."""

    unique_id = uuid4().hex[:8]

    person_data = {
        "lname": f"Smith_{unique_id}"
    }

    response = api_client.post(data=person_data)

    print("Missing first name:", response.status_code)
    print(response.text)

    assert response.status_code == 201

    response_data = response.json()

    assert response_data["fname"] is None
    assert response_data["lname"] == person_data["lname"]


def test_create_person_without_last_name(api_client):
    """Verify API behavior when last name is missing."""

    unique_id = uuid4().hex[:8]

    person_data = {
        "fname": f"John_{unique_id}"
    }

    response = api_client.post(data=person_data)

    print("Missing last name:", response.status_code)
    print(response.text)

    assert response.status_code == 201

    response_data = response.json()

    assert response_data["fname"] == person_data["fname"]
    assert response_data["lname"] is None


def test_create_person_with_empty_data(api_client):
    """Verify API behavior with an empty request body."""

    person_data = {}

    response = api_client.post(data=person_data)

    print("Empty request body:", response.status_code)
    print(response.text)

    assert response.status_code in (201, 409)

    if response.status_code == 201:
        response_data = response.json()

        assert response_data["fname"] is None
        assert response_data["lname"] is None

    else:
        response_data = response.json()
        assert response_data["title"] == "Conflict"


def test_create_person_with_empty_strings(api_client):
    """Verify API behavior with empty string values."""

    person_data = {
        "fname": "",
        "lname": ""
    }

    response = api_client.post(data=person_data)

    print("Empty strings:", response.status_code)
    print(response.text)

    assert response.status_code in (201, 409)

    if response.status_code == 201:
        response_data = response.json()

        assert response_data["fname"] == ""
        assert response_data["lname"] == ""

    else:
        response_data = response.json()
        assert response_data["title"] == "Conflict"


def test_create_person_with_whitespace(api_client):
    """Verify API behavior with whitespace-only names."""

    person_data = {
        "fname": "   ",
        "lname": "   "
    }

    response = api_client.post(data=person_data)

    print("Whitespace-only names:", response.status_code)
    print(response.text)

    assert response.status_code in (201, 409)

    if response.status_code == 201:
        response_data = response.json()

        assert response_data["fname"] == "   "
        assert response_data["lname"] == "   "

    else:
        response_data = response.json()
        assert response_data["title"] == "Conflict"


def test_create_person_with_leading_trailing_spaces(api_client):
    """Verify whether API preserves leading and trailing spaces."""

    unique_id = uuid4().hex[:8]

    person_data = {
        "fname": f"  John_{unique_id}  ",
        "lname": f"  Smith_{unique_id}  "
    }

    response = api_client.post(data=person_data)

    print("Leading/trailing spaces:", response.status_code)
    print(response.text)

    assert response.status_code == 201

    response_data = response.json()

    assert response_data["fname"] == person_data["fname"]
    assert response_data["lname"] == person_data["lname"]


def test_create_person_with_numeric_names(api_client):
    """Verify API rejects numeric values for name fields."""

    person_data = {
        "fname": 12345,
        "lname": 67890
    }

    response = api_client.post(data=person_data)

    print("Numeric names:", response.status_code)
    print(response.text)

    assert response.status_code == 400

    response_data = response.json()

    assert response_data["title"] == "Bad Request"
    assert "not of type 'string'" in response_data["detail"]
