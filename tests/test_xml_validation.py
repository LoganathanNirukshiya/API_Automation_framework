from utils.xml_validator import parse_xml_response


def test_valid_person_xml_response():

    xml_response = """
    <person>
        <id>101</id>
        <fname>John</fname>
        <lname>Smith</lname>
        <email>john@example.com</email>
        <address>
            <city>Colombo</city>
            <country>Sri Lanka</country>
        </address>
    </person>
    """

    # Parse XML response
    root = parse_xml_response(xml_response)

    # Validate root element
    assert root.tag == "person"

    # Validate basic elements
    assert root.findtext("id") == "101"
    assert root.findtext("fname") == "John"
    assert root.findtext("lname") == "Smith"
    assert root.findtext("email") == "john@example.com"

    # Validate nested elements
    assert root.findtext("address/city") == "Colombo"
    assert root.findtext("address/country") == "Sri Lanka"