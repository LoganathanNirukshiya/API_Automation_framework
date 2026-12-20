
from jsonschema import validate


def validate_json_schema(response_data, schema):
    validate(
        instance=response_data,
        schema=schema
    )
