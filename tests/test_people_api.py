
from datetime import datetime
from assertpy import assert_that
from utils.assertions import (
    assert_status_code,
    assert_response_not_empty
)
import pytest
from assertpy import assert_that

from utils.json_validator import validate_json_schema


def test_people_response_schema(api_client):

    response = api_client.get()

    assert_status_code(response, 200)

    people = response.json()

    person_schema = {
        "type": "array",
        "items": {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "fname": {"type": "string"},
                "lname": {"type": "string"},
                "email": {"type": "string"}
            },
            "required": ["id", "fname", "lname", "email"]
        }
    }

    validate_json_schema(people, person_schema)
def test_response_status_with_assertpy(api_client):

    response = api_client.get()

    assert_that(response.status_code).is_equal_to(200)

    assert_that(response.json()).is_not_empty()
    
def test_get_all_people_with_reusable_assertions(api_client):

    response = api_client.get()

    assert_status_code(response, 200)
    assert_response_not_empty(response)
def test_get_all_people(api_client):

    response = api_client.get()

    assert response.status_code == 200

    people = response.json()

    assert isinstance(people, list)


def test_get_single_person(api_client):

    # Retrieve all people
    response = api_client.get()

    assert response.status_code == 200

    people = response.json()

    # Make sure at least one person exists
    assert len(people) > 0

    # Get the first person's ID
    person_id = people[0]["person_id"]

    # Retrieve a specific person
    response = api_client.get(f"/{person_id}")

    assert response.status_code == 200

    person = response.json()

    # Validate person details
    assert person["person_id"] == person_id
    assert "fname" in person
    assert "lname" in person


def test_create_person(api_client):

    unique_name = datetime.now().strftime("%Y%m%d%H%M%S")

    new_person = {
        "fname": "Automation",
        "lname": f"Tester{unique_name}",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Create person
    response = api_client.post(data=new_person)

    assert response.status_code == 201

    created_person = response.json()

    # Validate response data
    assert created_person["fname"] == new_person["fname"]
    assert created_person["lname"] == new_person["lname"]
    assert "person_id" in created_person


def test_update_person(api_client):

    unique_name = datetime.now().strftime("%Y%m%d%H%M%S")

    # Create a person first
    new_person = {
        "fname": "Update",
        "lname": f"Tester{unique_name}",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    create_response = api_client.post(data=new_person)

    assert create_response.status_code == 201

    person_id = create_response.json()["person_id"]

    # Prepare updated details
    updated_person = {
        "fname": "Updated",
        "lname": f"Person{unique_name}",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Update person
    response = api_client.put(
        f"/{person_id}",
        data=updated_person
    )

    assert response.status_code == 200

    updated_data = response.json()

    # Validate updated details
    assert updated_data["person_id"] == person_id
    assert updated_data["fname"] == updated_person["fname"]
    assert updated_data["lname"] == updated_person["lname"]


def test_delete_person(api_client):

    unique_name = datetime.now().strftime("%Y%m%d%H%M%S")

    # Create a person first
    new_person = {
        "fname": "Delete",
        "lname": f"Tester{unique_name}",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    create_response = api_client.post(data=new_person)

    assert create_response.status_code == 201

    person_id = create_response.json()["person_id"]

    # Delete person
    response = api_client.delete(f"/{person_id}")

    assert response.status_code in [200, 204]

    # Verify deletion
    get_response = api_client.get(f"/{person_id}")

    assert get_response.status_code == 404

