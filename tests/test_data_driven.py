import pytest
from assertpy import assert_that
from utils.data_generator import generate_person_data


@pytest.mark.parametrize("test_number", range(3))
def test_create_person_with_dynamic_data(api_client, test_number):

    # Generate random person data
    person_data = generate_person_data()

    print(f"\nGenerated Data: {person_data}")

    # Send POST request
    response = api_client.post(data=person_data)

    print(f"Status Code: {response.status_code}")

    # Validate response
    assert_that(response.status_code).is_equal_to(201)