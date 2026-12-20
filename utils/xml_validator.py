import xml.etree.ElementTree as ET


def parse_xml_response(xml_response):

    try:
        root = ET.fromstring(xml_response)

        return root

    except ET.ParseError as error:
        raise AssertionError(f"Invalid XML response: {error}")