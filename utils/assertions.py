
from assertpy import assert_that


def assert_status_code(response, expected_status):
    assert_that(response.status_code).is_equal_to(expected_status)


def assert_response_not_empty(response):
    assert_that(response.json()).is_not_empty()


def assert_json_field(response, field, expected_value):
    response_data = response.json()

    assert_that(response_data).contains_key(field)
    assert_that(response_data[field]).is_equal_to(expected_value)


def assert_response_time(response, max_time):
    assert_that(response.elapsed.total_seconds()).is_less_than_or_equal_to(max_time)
