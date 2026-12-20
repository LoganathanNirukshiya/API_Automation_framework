import pytest
from assertpy import assert_that


@pytest.mark.parametrize(
    "fname, lname",
    [
        ("John", "Smith"),
        ("Sarah", "Johnson"),
        ("David", "Perera"),
        ("Nimal", "Fernando"),
    ]
)
def test_create_person_with_different_data(api_client, fname, lname):

    person_data = {
        "fname": fname,
        "lname": lname
    }

    # Send POST request
    response = api_client.post(data=person_data)

    # Validate response status
    assert_that(response.status_code).is_equal_to(201)

    # Retrieve all people
    get_response = api_client.get()

    assert_that(get_response.status_code).is_equal_to(200)

    people = get_response.json()

    # Verify the newly created person exists
    person_exists = any(
        person["fname"] == fname and person["lname"] == lname
        for person in people
    )

    assert_that(person_exists).is_true()