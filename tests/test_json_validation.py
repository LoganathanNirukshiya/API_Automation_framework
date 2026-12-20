from utils.json_validator import validate_json_schema


def test_valid_person_json():

    person = {
        "id": 101,
        "fname": "John",
        "lname": "Smith",
        "email": "john@example.com"
    }

    person_schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer"},
            "fname": {"type": "string"},
            "lname": {"type": "string"},
            "email": {"type": "string"}
        },
        "required": ["id", "fname", "lname", "email"]
    }

    validate_json_schema(person, person_schema)